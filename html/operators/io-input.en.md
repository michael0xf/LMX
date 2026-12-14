# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\input`.

Events report input changes, while state queries return the current position, button or axis. Select a device, process events and use its scales and identifiers; a gamepad exposes a standard layout over a particular joystick.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L409) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3342)

  Dismiss the composition window/IME without disabling the subsystem.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L3342):**

  ```lm2
  io\input\sdl\ClearComposition(input_window)
  ```

  <a id="worked-capi_6dbbc8528d27c9c3"></a>
  **LMX example · `SDL_ClearComposition`**

  Record the answer from `ClearComposition` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\ClearComposition(window)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StartTextInput
  sa: SDL_StopTextInput

  </details>

  **C implementation:** [SDL_video.c:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5913)

  Source: [SDL_keyboard.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-520) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_keyboard.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-534) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6dbbc8528d27c9c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ClearComposition](https://wiki.libsdl.org/SDL3/SDL_ClearComposition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Name is the textual key name for GetKeyFromName; key is an SDL_Keycode for the reverse GetKeyName conversion.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1383)

  Get a key code from a human-readable name.

  **Result:** key code, or `SDLK_UNKNOWN` if the name wasn't recognized; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L1383):**

  ```lm2
  io\input\sdl\GetKeyFromName(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyFromScancode
  sa: SDL_GetKeyName
  sa: SDL_GetScancodeFromName

  </details>

  **C implementation:** [SDL_keymap.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=en#line-1163)

  Source: [SDL_keyboard.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-342) · [LMX adapter: io.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1376) · [SDL_keyboard.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-357) · [LMX adapter: io.lm2:1376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1376)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eb789bddde65498a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyFromName](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L1215)

  Get a human-readable name for a key.

  **Result:** a UTF-8 encoded string of the key name.

  **Call shape [`SDL_GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L1215):**

  ```lm2
  io\input\sdl\GetKeyName(input_key)
  ```

  <a id="worked-capi_4e0b7d6bcd10dce3"></a>
  **LMX example · `SDL_GetKeyName`**

  Save the address returned by `GetKeyName` and check it before accessing the data.

  ```lm2
  const: address :@char io\input\sdl\GetKeyName(key)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  If the key doesn't have a name, this function returns an empty string ("").

  Letters will be presented in their uppercase form, if applicable.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyFromName
  sa: SDL_GetKeyFromScancode
  sa: SDL_GetScancodeFromKey

  </details>

  **C implementation:** [SDL_keymap.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=en#line-1105)

  Source: [SDL_keyboard.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-322) · [LMX adapter: io.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1208) · [SDL_keyboard.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-340) · [LMX adapter: io.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4e0b7d6bcd10dce3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyName](https://wiki.libsdl.org/SDL3/SDL_GetKeyName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Keys and text input

Key codes and text input have separate representations; use the form matching the event kind.

| Arguments | Purpose and use |
| --- | --- |
| `scancode`, `key`, `name` | Scancode identifies a physical key; key is an SDL_Keycode. Name is used for lookup by name or naming a scancode. |
| `modstate`, `key_event` | GetKeyFromScancode takes a modifier mask and key_event: true for a keycode used in keyboard events. Conversely, GetScancodeFromKey writes required modifiers through modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id selects a keyboard; count receives the keyboard-list length, and numkeys the returned key-state array length. |
| `window`, `props` | Window selects the text-input window; props configures StartTextInputWithProperties. Start/Stop enables or disables input; Active/ScreenKeyboardShown queries state. |
| `rect`, `cursor` | SetTextInputArea takes a rectangle in window coordinates and a cursor offset relative to rect.x. GetTextInputArea writes those values through output rect/cursor pointers. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1609)

  Get the key code corresponding to the given scancode according to the current keyboard layout.

  **Result:** the SDL_Keycode that corresponds to the given SDL_Scancode.

  **Call shape [`SDL_GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L1609):**

  ```lm2
  io\input\sdl\GetKeyFromScancode(input_scancode input_modstate input_key_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you want to get the keycode as it would be delivered in key events,
  including options specified in SDL_HINT_KEYCODE_OPTIONS, then you should
  pass `key_event` as true. Otherwise this function simply translates the
  scancode based on the given modifier state.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyName
  sa: SDL_GetScancodeFromKey

  </details>

  **C implementation:** [SDL_keyboard.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-491)

  Source: [SDL_keyboard.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-216) · [LMX adapter: io.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1598) · [SDL_keyboard.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-238) · [LMX adapter: io.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1598)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ac0a8507096d5ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyFromScancode](https://wiki.libsdl.org/SDL3/SDL_GetKeyFromScancode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2733)

  Query the window which currently has keyboard focus.

  **Result:** the window with keyboard focus.

  **Call shape [`SDL_GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L2733):**

  ```lm2
  io\input\sdl\GetKeyboardFocus()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_keyboard.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-327)

  Source: [SDL_keyboard.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-117) · [LMX adapter: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2726) · [SDL_keyboard.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-126) · [LMX adapter: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72b07aac0378632b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyboardFocus](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardFocus) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L1203)

  Get the name of a keyboard.

  **Result:** the name of the selected keyboard or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L1203):**

  ```lm2
  io\input\sdl\GetKeyboardNameForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns "" if the keyboard doesn't have a name.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyboards

  </details>

  **C implementation:** [SDL_keyboard.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-201)

  Source: [SDL_keyboard.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-100) · [LMX adapter: io.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1196) · [SDL_keyboard.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-115) · [LMX adapter: io.lm2:1196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_360fe4cc7c93bdcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyboardNameForID](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3526)

  Get a snapshot of the current state of the keyboard.

  **Result:** a pointer to an array of key states.

  **Call shape [`SDL_GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L3526):**

  ```lm2
  io\input\sdl\GetKeyboardState(input_numkeys)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pointer returned is a pointer to an internal SDL array. It will be
  valid for the whole lifetime of the application and should not be freed by
  the caller.

  A array element with a value of true means that the key is pressed and a
  value of false means that it is not. Indexes into this array are obtained
  by using SDL_Scancode values.

  Use SDL_PumpEvents() to update the state array.

  This function gives you the current state after all events have been
  processed, so if a key or button has been pressed and released before you
  process events, then the pressed state will never show up in the
  SDL_GetKeyboardState() calls.

  Note: This function doesn't take into account whether shift has been
  pressed or not.

  Note that this function is "thread safe," in that calling it from two
  threads at once will return the same array and that it won't be reallocated
  or free'd without warning, as more events arrive, the contents of this
  array may change without warning or any sort of thread synchronization. For
  apps that need precision, it is better to use the key events in the SDL
  event queue.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PumpEvents
  sa: SDL_ResetKeyboard

  </details>

  **C implementation:** [SDL_keyboard.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-935)

  Source: [SDL_keyboard.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-128) · [LMX adapter: io.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3519) · [SDL_keyboard.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-166) · [LMX adapter: io.lm2:3519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3519)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d8358dbf09a9888e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyboardState](https://wiki.libsdl.org/SDL3/SDL_GetKeyboardState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3479)

  Get a list of currently connected keyboards.

  **Result:** a 0 terminated array of keyboards instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L3479):**

  ```lm2
  io\input\sdl\GetKeyboards(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this will include any device or virtual driver that includes
  keyboard functionality, including some mice, KVM switches, motherboard
  power buttons, etc. You should wait for input from a device before you
  consider it actively in use.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyboardNameForID
  sa: SDL_HasKeyboard

  </details>

  **C implementation:** [SDL_keyboard.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-177)

  Source: [SDL_keyboard.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-77) · [LMX adapter: io.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3471) · [SDL_keyboard.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-98) · [LMX adapter: io.lm2:3471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_df4ba46500c736ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetKeyboards](https://wiki.libsdl.org/SDL3/SDL_GetKeyboards) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1578)

  Get the scancode corresponding to the given key code according to the current keyboard layout.

  **Result:** the SDL_Scancode that corresponds to the given SDL_Keycode.

  **Call shape [`SDL_GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L1578):**

  ```lm2
  io\input\sdl\GetScancodeFromKey(input_key input_modstate)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that there may be multiple scancode+modifier states that can generate
  this keycode, this will just return the first one found.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyFromScancode
  sa: SDL_GetScancodeName

  </details>

  **C implementation:** [SDL_keyboard.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-521)

  Source: [SDL_keyboard.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-240) · [LMX adapter: io.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1568) · [SDL_keyboard.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-259) · [LMX adapter: io.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1568)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a6f244090084ffa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetScancodeFromKey](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromKey) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1395)

  Get a scancode from a human-readable name.

  **Result:** the SDL_Scancode, or `SDL_SCANCODE_UNKNOWN` if the name wasn't
  recognized; call SDL_GetError() for more information.

  **Call shape [`SDL_GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L1395):**

  ```lm2
  io\input\sdl\GetScancodeFromName(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyFromName
  sa: SDL_GetScancodeFromKey
  sa: SDL_GetScancodeName

  </details>

  **C implementation:** [SDL_keymap.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=en#line-1083)

  Source: [SDL_keyboard.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-305) · [LMX adapter: io.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1387) · [SDL_keyboard.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-320) · [LMX adapter: io.lm2:1387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6431c9f46da24435).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetScancodeFromName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeFromName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1263)

  Get a human-readable name for a scancode.

  **Result:** a pointer to the name for the scancode. If the scancode doesn't
  have a name this function returns an empty string ("").

  **Call shape [`SDL_GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1263):**

  ```lm2
  io\input\sdl\GetScancodeName(input_scancode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **Warning**: The returned name is by design not stable across platforms,
  e.g. the name for `SDL_SCANCODE_LGUI` is "Left GUI" under Linux but "Left
  Windows" under Microsoft Windows, and some scancodes like
  `SDL_SCANCODE_NONUSBACKSLASH` don't have any name at all. There are even
  scancodes that share names, e.g. `SDL_SCANCODE_RETURN` and
  `SDL_SCANCODE_RETURN2` (both called "Return"). This function is therefore
  unsuitable for creating a stable cross-platform two-way mapping between
  strings and scancodes.

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetScancodeFromKey
  sa: SDL_GetScancodeFromName
  sa: SDL_SetScancodeName

  </details>

  **C implementation:** [SDL_keymap.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=en#line-1066)

  Source: [SDL_keyboard.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-279) · [LMX adapter: io.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1255) · [SDL_keyboard.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-303) · [LMX adapter: io.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9505d0cd4f11c22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetScancodeName](https://wiki.libsdl.org/SDL3/SDL_GetScancodeName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2517)

  Get the area used to type Unicode text input.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2517):**

  ```lm2
  io\input\sdl\GetTextInputArea(input_window input_rect input_cursor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns the values previously set by SDL_SetTextInputArea().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextInputArea

  </details>

  **C implementation:** [SDL_video.c:5900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5900)

  Source: [SDL_keyboard.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-559) · [LMX adapter: io.lm2:2506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2506) · [SDL_keyboard.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-578) · [LMX adapter: io.lm2:2506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_840d8d2c71697fc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_GetTextInputArea) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2647)

  Return whether a keyboard is currently connected.

  **Result:** true if a keyboard is connected, false otherwise.

  **Call shape [`SDL_HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2647):**

  ```lm2
  io\input\sdl\HasKeyboard()
  ```

  <a id="worked-capi_7f7a1620a0dc5748"></a>
  **LMX example · `SDL_HasKeyboard`**

  Record the answer from `HasKeyboard` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasKeyboard()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyboards

  </details>

  **C implementation:** [SDL_keyboard.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-172)

  Source: [SDL_keyboard.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-64) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_keyboard.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-75) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f7a1620a0dc5748).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasKeyboard](https://wiki.libsdl.org/SDL3/SDL_HasKeyboard) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2661)

  Check whether the platform has screen keyboard support.

  **Result:** true if the platform has some screen keyboard support or false if
  not.

  **Call shape [`SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L2661):**

  ```lm2
  io\input\sdl\HasScreenKeyboardSupport()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StartTextInput
  sa: SDL_ScreenKeyboardShown

  </details>

  **C implementation:** [SDL_video.c:5923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5923)

  Source: [SDL_keyboard.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-580) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_keyboard.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-593) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7072fcd51df93aaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasScreenKeyboardSupport](https://wiki.libsdl.org/SDL3/SDL_HasScreenKeyboardSupport) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2760)

  Clear the state of the keyboard.

  **Call shape [`SDL_ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2760):**

  ```lm2
  io\input\sdl\ResetKeyboard()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will generate key up events for all pressed keys.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyboardState

  </details>

  **C implementation:** [SDL_keyboard.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-224)

  Source: [SDL_keyboard.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-168) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743) · [SDL_keyboard.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-179) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c77a6b81ccfa87d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResetKeyboard](https://wiki.libsdl.org/SDL3/SDL_ResetKeyboard) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3356)

  Check whether the screen keyboard is shown for given window.

  **Result:** true if screen keyboard is shown or false if not.

  **Call shape [`SDL_ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L3356):**

  ```lm2
  io\input\sdl\ScreenKeyboardShown(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasScreenKeyboardSupport

  </details>

  **C implementation:** [SDL_video.c:5931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5931)

  Source: [SDL_keyboard.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-595) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_keyboard.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-607) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0ecf0161fe6a269).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer keyboard](https://en.wikipedia.org/wiki/Computer_keyboard) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ScreenKeyboardShown](https://wiki.libsdl.org/SDL3/SDL_ScreenKeyboardShown) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1624)

  Set a human-readable name for a scancode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1624):**

  ```lm2
  io\input\sdl\SetScancodeName(input_scancode input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function is not thread safe.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetScancodeName

  </details>

  **C implementation:** [SDL_keymap.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keymap.c&lang=en#line-1056)

  Source: [SDL_keyboard.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-261) · [LMX adapter: io.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1614) · [SDL_keyboard.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-277) · [LMX adapter: io.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a09aeab3a81af3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetScancodeName](https://wiki.libsdl.org/SDL3/SDL_SetScancodeName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2534)

  Set the area used to type Unicode text input.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2534):**

  ```lm2
  io\input\sdl\SetTextInputArea(input_window input_rect input_cursor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Native input methods may place a window with word suggestions near the
  cursor, without covering the text being entered.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetTextInputArea
  sa: SDL_StartTextInput

  </details>

  **C implementation:** [SDL_video.c:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5880)

  Source: [SDL_keyboard.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-536) · [LMX adapter: io.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2522) · [SDL_keyboard.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-557) · [LMX adapter: io.lm2:2522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c8d853dc1163a97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetTextInputArea](https://wiki.libsdl.org/SDL3/SDL_SetTextInputArea) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3363)

  Start accepting Unicode text input events in a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L3363):**

  ```lm2
  io\input\sdl\StartTextInput(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will enable text input (SDL_EVENT_TEXT_INPUT and
  SDL_EVENT_TEXT_EDITING events) in the specified window. Please use this
  function paired with SDL_StopTextInput().

  Text input events are not received by default.

  On some platforms using this function shows the screen keyboard and/or
  activates an IME, which can prevent some key press events from being passed
  through.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextInputArea
  sa: SDL_StartTextInputWithProperties
  sa: SDL_StopTextInput
  sa: SDL_TextInputActive

  </details>

  **C implementation:** [SDL_video.c:5805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5805)

  Source: [SDL_keyboard.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-359) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_keyboard.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-385) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bf5495e7317546e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StartTextInput](https://wiki.libsdl.org/SDL3/SDL_StartTextInput) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2474)

  Start accepting Unicode text input events in a window, with properties describing the input.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L2474):**

  ```lm2
  io\input\sdl\StartTextInputWithProperties(input_window input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will enable text input (SDL_EVENT_TEXT_INPUT and
  SDL_EVENT_TEXT_EDITING events) in the specified window. Please use this
  function paired with SDL_StopTextInput().

  Text input events are not received by default.

  On some platforms using this function shows the screen keyboard and/or
  activates an IME, which can prevent some key press events from being passed
  through.

  These are the supported properties:

  - `SDL_PROP_TEXTINPUT_TYPE_NUMBER` - an SDL_TextInputType value that
  describes text being input, defaults to SDL_TEXTINPUT_TYPE_TEXT.
  - `SDL_PROP_TEXTINPUT_CAPITALIZATION_NUMBER` - an SDL_Capitalization value
  that describes how text should be capitalized, defaults to
  SDL_CAPITALIZE_SENTENCES for normal text entry, SDL_CAPITALIZE_WORDS for
  SDL_TEXTINPUT_TYPE_TEXT_NAME, and SDL_CAPITALIZE_NONE for e-mail
  addresses, usernames, and passwords.
  - `SDL_PROP_TEXTINPUT_AUTOCORRECT_BOOLEAN` - true to enable auto completion
  and auto correction, defaults to true.
  - `SDL_PROP_TEXTINPUT_MULTILINE_BOOLEAN` - true if multiple lines of text
  are allowed. This defaults to true if SDL_HINT_RETURN_KEY_HIDES_IME is
  "0" or is not set, and defaults to false if SDL_HINT_RETURN_KEY_HIDES_IME
  is "1".

  On Android you can directly specify the input type:

  - `SDL_PROP_TEXTINPUT_ANDROID_INPUTTYPE_NUMBER` - the text input type to
  use, overriding other properties. This is documented at
  https://developer.android.com/reference/android/text/InputType

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetTextInputArea
  sa: SDL_StartTextInput
  sa: SDL_StopTextInput
  sa: SDL_TextInputActive

  </details>

  **C implementation:** [SDL_video.c:5810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5810)

  Source: [SDL_keyboard.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-430) · [LMX adapter: io.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2465) · [SDL_keyboard.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-480) · [LMX adapter: io.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_918091dbb44f9e57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StartTextInputWithProperties](https://wiki.libsdl.org/SDL3/SDL_StartTextInputWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3370)

  Stop receiving any text input events in a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L3370):**

  ```lm2
  io\input\sdl\StopTextInput(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If SDL_StartTextInput() showed the screen keyboard, this function will hide
  it.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StartTextInput

  </details>

  **C implementation:** [SDL_video.c:5859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5859)

  Source: [SDL_keyboard.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-502) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_keyboard.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-518) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff9db53d69aa1e94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StopTextInput](https://wiki.libsdl.org/SDL3/SDL_StopTextInput) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3377)

  Check whether or not Unicode text input events are enabled for a window.

  **Result:** true if text input events are enabled else false.

  **Call shape [`SDL_TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L3377):**

  ```lm2
  io\input\sdl\TextInputActive(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StartTextInput

  </details>

  **C implementation:** [SDL_video.c:5852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5852)

  Source: [SDL_keyboard.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-488) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_keyboard.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-500) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bd121a7dbc5c20a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_TextInputActive](https://wiki.libsdl.org/SDL3/SDL_TextInputActive) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

No arguments. Returns the current SDL_Keymod keyboard-modifier mask.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L2609)

  Get the current key modifier state for the keyboard.

  **Result:** an OR'd combination of the modifier keys for the keyboard.

  **Call shape [`SDL_GetModState`](../../docs/core_catalog/bindings/io.lm2#L2609):**

  ```lm2
  io\input\sdl\GetModState()
  ```

  <a id="worked-capi_c4dd0821b877ea31"></a>
  **LMX example · `SDL_GetModState`**

  Collect the inputs of `GetModState` in one method description.

  ```lm2
  ReadGetModState:
      return: io\input\sdl\SDL_Keymod
      run:
          return: io\input\sdl\GetModState()
  ```

  Calling `run` yields a `SDL_Keymod` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetKeyboardState
  sa: SDL_SetModState

  </details>

  **C implementation:** [SDL_keyboard.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-945)

  Source: [SDL_keyboard.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-181) · [LMX adapter: io.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2602) · [SDL_keyboard.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-193) · [LMX adapter: io.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4dd0821b877ea31).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetModState](https://wiki.libsdl.org/SDL3/SDL_GetModState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Modstate is the new SDL_Keymod mask to store as current modifier state.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L1225)

  Set the current key modifier state for the keyboard.

  **Call shape [`SDL_SetModState`](../../docs/core_catalog/bindings/io.lm2#L1225):**

  ```lm2
  io\input\sdl\SetModState(input_modstate)
  ```

  <a id="worked-capi_ae0437e300527836"></a>
  **LMX example · `SDL_SetModState`**

  Call `SetModState` only after a settings change.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetModState(modstate)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  The inverse of SDL_GetModState(), SDL_SetModState() allows you to impose
  modifier key states on your application. Simply pass your desired modifier
  states into `modstate`. This value may be a bitwise, OR'd combination of
  SDL_Keymod values.

  This does not change the keyboard state, only the key modifier flags that
  SDL reports.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetModState

  </details>

  **C implementation:** [SDL_keyboard.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_keyboard.c&lang=en#line-952)

  Source: [SDL_keyboard.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-195) · [LMX adapter: io.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1220) · [SDL_keyboard.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_keyboard.h&lang=en#line-214) · [LMX adapter: io.lm2:1220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1220)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae0437e300527836).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetModState](https://wiki.libsdl.org/SDL3/SDL_SetModState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2583)

  Capture the mouse and to track input outside an SDL window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L2583):**

  ```lm2
  io\input\sdl\CaptureMouse(input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Capturing enables your app to obtain mouse events globally, instead of just
  within your window. Not all video targets support this function. When
  capturing is enabled, the current window will get all mouse events, but
  unlike relative mode, no change is made to the cursor and it is not
  restrained to your window.

  This function may also deny mouse input to other windows--both those in
  your application and others on the system--so you should use this function
  sparingly, and in small bursts. For example, you might want to track the
  mouse while the user is dragging something, until the user releases a mouse
  button. It is not recommended that you capture the mouse for long periods
  of time, such as the entire time your app is running. For that, you should
  probably use SDL_SetWindowRelativeMouseMode() or SDL_SetWindowMouseGrab(),
  depending on your goals.

  While captured, mouse events still report coordinates relative to the
  current (foreground) window, but those coordinates may be outside the
  bounds of the window (including negative values). Capturing is only allowed
  for the foreground window. If the window loses focus while capturing, the
  capture will be disabled automatically.

  While capturing is enabled, the current window will have the
  `SDL_WINDOW_MOUSE_CAPTURE` flag set.

  Please note that SDL will attempt to "auto capture" the mouse while the
  user is pressing a button; this is to try and make mouse behavior more
  consistent between platforms, and deal with the common case of a user
  dragging the mouse outside of the window. This means that if you are
  calling SDL_CaptureMouse() only to deal with this situation, you do not
  have to (although it is safe to do so). If this causes problems for your
  app, you can disable auto capture by setting the
  `SDL_HINT_MOUSE_AUTO_CAPTURE` hint to zero.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGlobalMouseState

  </details>

  **C implementation:** [SDL_mouse.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1482)

  Source: [SDL_mouse.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-492) · [LMX adapter: io.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2576) · [SDL_mouse.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-538) · [LMX adapter: io.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2576)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5b64df7b2c0c91f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CaptureMouse](https://wiki.libsdl.org/SDL3/SDL_CaptureMouse) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2619)

  Return whether the cursor is currently being shown.

  **Result:** `true` if the cursor is being shown, or `false` if the cursor is
  hidden.

  **Call shape [`SDL_CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L2619):**

  ```lm2
  io\input\sdl\CursorVisible()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HideCursor
  sa: SDL_ShowCursor

  </details>

  **C implementation:** [SDL_mouse.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1951)

  Source: [SDL_mouse.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-792) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_mouse.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-805) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97116dbd30d7627b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CursorVisible](https://wiki.libsdl.org/SDL3/SDL_CursorVisible) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2654)

  Return whether a mouse is currently connected.

  **Result:** true if a mouse is connected, false otherwise.

  **Call shape [`SDL_HasMouse`](../../docs/core_catalog/bindings/io.lm2#L2654):**

  ```lm2
  io\input\sdl\HasMouse()
  ```

  <a id="worked-capi_5bff44e04e67d691"></a>
  **LMX example · `SDL_HasMouse`**

  Record the answer from `HasMouse` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasMouse()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMice

  </details>

  **C implementation:** [SDL_mouse.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-393)

  Source: [SDL_mouse.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-215) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_mouse.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-226) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bff44e04e67d691).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasMouse](https://wiki.libsdl.org/SDL3/SDL_HasMouse) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2668)

  Hide the cursor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_HideCursor`](../../docs/core_catalog/bindings/io.lm2#L2668):**

  ```lm2
  io\input\sdl\HideCursor()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CursorVisible
  sa: SDL_ShowCursor

  </details>

  **C implementation:** [SDL_mouse.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1940)

  Source: [SDL_mouse.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-777) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_mouse.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-790) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_51f0ab7c36d43939).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HideCursor](https://wiki.libsdl.org/SDL3/SDL_HideCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2696)

  Show the cursor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L2696):**

  ```lm2
  io\input\sdl\ShowCursor()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CursorVisible
  sa: SDL_HideCursor

  </details>

  **C implementation:** [SDL_mouse.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1924)

  Source: [SDL_mouse.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-762) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_mouse.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-775) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6fe18f9ca4658dcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowCursor](https://wiki.libsdl.org/SDL3/SDL_ShowCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1444)

  Move the mouse to the given position in global screen space.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L1444):**

  ```lm2
  io\input\sdl\WarpMouseGlobal(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a mouse motion event.

  A failure of this function usually means that it is unsupported by a
  platform.

  Note that this function will appear to succeed, but not actually move the
  mouse when used over Microsoft Remote Desktop.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WarpMouseInWindow

  </details>

  **C implementation:** [SDL_mouse.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1347)

  Source: [SDL_mouse.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-408) · [LMX adapter: io.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1436) · [SDL_mouse.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-430) · [LMX adapter: io.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1436)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c8ed05408431e634).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WarpMouseGlobal](https://wiki.libsdl.org/SDL3/SDL_WarpMouseGlobal) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2487)

  Move the mouse cursor to the given position within the window.

  **Call shape [`SDL_WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L2487):**

  ```lm2
  io\input\sdl\WarpMouseInWindow(input_window input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a mouse motion event if relative mode is not
  enabled. If relative mode is enabled, you can force mouse events for the
  warp by setting the SDL_HINT_MOUSE_RELATIVE_WARP_MOTION hint.

  Note that this function will appear to succeed, but not actually move the
  mouse when used over Microsoft Remote Desktop.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_WarpMouseGlobal

  </details>

  **C implementation:** [SDL_mouse.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1339)

  Source: [SDL_mouse.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-384) · [LMX adapter: io.lm2:2479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2479) · [SDL_mouse.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-405) · [LMX adapter: io.lm2:2479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2479)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a101f5e59286f219).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WarpMouseInWindow](https://wiki.libsdl.org/SDL3/SDL_WarpMouseInWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor reads two bit arrays for w × h pixels: data colors and mask. Width w is a multiple of 8; bits are packed by row. |
| `frames`, `frame_count`, `surface` | CreateColorCursor takes a surface image. CreateAnimatedCursor reads frame_count entries in frames, each describing an image and its duration. |
| `hot_x`, `hot_y` | The hotspot inside the image, in pixels: 0 ≤ hot_x < width and 0 ≤ hot_y < height. |
| `id` | An SDL_SystemCursor selects a standard system cursor. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1667)

  Create an animated color cursor.

  **Result:** the new cursor on success or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L1667):**

  ```lm2
  io\input\sdl\CreateAnimatedCursor(input_frames input_frame_count input_hot_x input_hot_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Animated cursors are composed of a sequential array of frames, specified as
  surfaces and durations in an array of SDL_CursorFrameInfo structs. The hot
  spot coordinates are universal to all frames, and all frames must have the
  same dimensions.

  Frame durations are specified in milliseconds. A duration of 0 implies an
  infinite frame time, and the animation will stop on that frame. To create a
  one-shot animation, set the duration of the last frame in the sequence to
  0.

  If this function is passed surfaces with alternate representations added
  with SDL_AddSurfaceAlternateImage(), the surfaces will be interpreted as
  the content to be used for 100% display scale, and the alternate
  representations will be used for high DPI situations. For example, if the
  original surfaces are 32x32, then on a 2x macOS display or 200% display
  scale on Windows, a 64x64 version of the image will be used, if available.
  If a matching version of the image isn't available, the closest larger size
  image will be downscaled to the appropriate size and be used instead, if
  available. Otherwise, the closest smaller image will be upscaled and be
  used instead.

  If the underlying platform does not support animated cursors, this function
  will fall back to creating a static color cursor using the first frame in
  the sequence.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_AddSurfaceAlternateImage
  sa: SDL_CreateCursor
  sa: SDL_CreateColorCursor
  sa: SDL_CreateSystemCursor
  sa: SDL_DestroyCursor
  sa: SDL_SetCursor

  </details>

  **C implementation:** [SDL_mouse.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1631)

  Source: [SDL_mouse.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-626) · [LMX adapter: io.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1656) · [SDL_mouse.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-672) · [LMX adapter: io.lm2:1656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1656)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cbc68503925a1364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateAnimatedCursor](https://wiki.libsdl.org/SDL3/SDL_CreateAnimatedCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2460)

  Create a color cursor.

  **Result:** the new cursor on success or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L2460):**

  ```lm2
  io\input\sdl\CreateColorCursor(input_surface input_hot_x input_hot_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this function is passed a surface with alternate representations added
  with SDL_AddSurfaceAlternateImage(), the surface will be interpreted as the
  content to be used for 100% display scale, and the alternate
  representations will be used for high DPI situations if
  SDL_HINT_MOUSE_DPI_SCALE_CURSORS is enabled. For example, if the original
  surface is 32x32, then on a 2x macOS display or 200% display scale on
  Windows, a 64x64 version of the image will be used, if available.

  If a
  matching version of the image isn't available, the closest larger size
  image will be downscaled to the appropriate size and be used instead, if
  available. Otherwise, the closest smaller image will be upscaled and be
  used instead.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage
  sa: SDL_CreateAnimatedCursor
  sa: SDL_CreateCursor
  sa: SDL_CreateSystemCursor
  sa: SDL_DestroyCursor
  sa: SDL_SetCursor

  </details>

  **C implementation:** [SDL_mouse.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1735)

  Source: [SDL_mouse.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-590) · [LMX adapter: io.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2450) · [SDL_mouse.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-622) · [LMX adapter: io.lm2:2450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6af18f3e93d96b93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateColorCursor](https://wiki.libsdl.org/SDL3/SDL_CreateColorCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2571)

  Create a cursor using the specified bitmap data and mask (in MSB format).

  **Result:** a new cursor with the specified parameters on success or NULL on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L2571):**

  ```lm2
  io\input\sdl\CreateCursor(input_data input_mask input_w input_h input_hot_x input_hot_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `mask` has to be in MSB (Most Significant Bit) format.

  The cursor width (`w`) must be a multiple of 8 bits.

  The cursor is created in black and white according to the following:

  - data=0, mask=1: white
  - data=1, mask=1: black
  - data=0, mask=0: transparent
  - data=1, mask=0: inverted color if possible, black if not.

  Cursors created with this function must be freed with SDL_DestroyCursor().

  If you want to have a color cursor, or create your cursor from an
  SDL_Surface, you should use SDL_CreateColorCursor(). Alternately, you can
  hide the cursor and draw your own as part of your game's rendering, but it
  will be bound to the framerate.

  Also, SDL_CreateSystemCursor() is available, which provides several
  readily-available system cursors to pick from.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateAnimatedCursor
  sa: SDL_CreateColorCursor
  sa: SDL_CreateSystemCursor
  sa: SDL_DestroyCursor
  sa: SDL_SetCursor

  </details>

  **C implementation:** [SDL_mouse.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1509)

  Source: [SDL_mouse.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-540) · [LMX adapter: io.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2555) · [SDL_mouse.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-585) · [LMX adapter: io.lm2:2555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9745ec2ea8f15b9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateCursor](https://wiki.libsdl.org/SDL3/SDL_CreateCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1275)

  Create a system cursor.

  **Result:** a cursor on success or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1275):**

  ```lm2
  io\input\sdl\CreateSystemCursor(input_id)
  ```

  <a id="worked-capi_969d47d23db58ec1"></a>
  **LMX example · `SDL_CreateSystemCursor`**

  Save the address returned by `CreateSystemCursor` and check it before accessing the data.

  ```lm2
  address :@io\input\sdl\SDL_Cursor io\input\sdl\CreateSystemCursor(id)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyCursor

  </details>

  **C implementation:** [SDL_mouse.c:1781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1781)

  Source: [SDL_mouse.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-677) · [LMX adapter: io.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1268) · [SDL_mouse.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-690) · [LMX adapter: io.lm2:1268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1268)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_969d47d23db58ec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateSystemCursor](https://wiki.libsdl.org/SDL3/SDL_CreateSystemCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Cursor is the created SDL cursor to release.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2799)

  Free a previously-created cursor.

  **Call shape [`SDL_DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L2799):**

  ```lm2
  io\input\sdl\DestroyCursor(input_cursor)
  ```

  <a id="worked-capi_e61edc4629b4fbe4"></a>
  **LMX example · `SDL_DestroyCursor`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      io\input\sdl\DestroyCursor(cursor)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `DestroyCursor`.

  <details>
  <summary>Details from the library documentation</summary>

  Use this function to free cursor resources created with SDL_CreateCursor(),
  SDL_CreateColorCursor() or SDL_CreateSystemCursor().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateAnimatedCursor
  sa: SDL_CreateColorCursor
  sa: SDL_CreateCursor
  sa: SDL_CreateSystemCursor

  </details>

  **C implementation:** [SDL_mouse.c:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1885)

  Source: [SDL_mouse.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-743) · [LMX adapter: io.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2794) · [SDL_mouse.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-760) · [LMX adapter: io.lm2:2794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e61edc4629b4fbe4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyCursor](https://wiki.libsdl.org/SDL3/SDL_DestroyCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `x`, `y` | Output pointers. GetGlobalMouseState reports screen position; GetMouseState reports position in the focused window; GetRelativeMouseState reports accumulated motion since the preceding call. |
| `window` | The window whose relative mouse mode is queried. |
| `count` | The output length of the mouse-ID array returned by GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus take no arguments and return the current cursor, default cursor or mouse-focused window.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2706)

  Get the active cursor.

  **Result:** the active cursor or NULL if there is no mouse.

  **Call shape [`SDL_GetCursor`](../../docs/core_catalog/bindings/io.lm2#L2706):**

  ```lm2
  io\input\sdl\GetCursor()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a pointer to the current cursor which is owned by the
  library. It is not necessary to free the cursor with SDL_DestroyCursor().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetCursor

  </details>

  **C implementation:** [SDL_mouse.c:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1865)

  Source: [SDL_mouse.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-712) · [LMX adapter: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2699) · [SDL_mouse.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-726) · [LMX adapter: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f524abb6fc123315).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCursor](https://wiki.libsdl.org/SDL3/SDL_GetCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2713)

  Get the default cursor.

  **Result:** the default cursor on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L2713):**

  ```lm2
  io\input\sdl\GetDefaultCursor()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You do not have to call SDL_DestroyCursor() on the return value, but it is
  safe to do so.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_mouse.c:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1875)

  Source: [SDL_mouse.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-728) · [LMX adapter: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2699) · [SDL_mouse.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-741) · [LMX adapter: io.lm2:2699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2699)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_541dcd8c2b6b9899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDefaultCursor](https://wiki.libsdl.org/SDL3/SDL_GetDefaultCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3416)

  Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.

  **Result:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Call shape [`SDL_GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L3416):**

  ```lm2
  io\input\sdl\GetGlobalMouseState(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function immediately queries the platform for the most recent
  asynchronous state, more costly than retrieving SDL's cached state in
  SDL_GetMouseState().

  Passing non-NULL pointers to `x` or `y` will write the destination with
  respective x or y coordinates relative to the desktop.

  In Relative Mode, the platform-cursor's position usually contradicts the
  SDL-cursor's position as manually calculated from SDL_GetMouseState() and
  SDL_GetWindowPosition.

  This function can be useful if you need to track the mouse outside of a
  specific window and SDL_CaptureMouse() doesn't fit your needs. For example,
  it could be useful if you need to track the mouse while dragging a window,
  where coordinates relative to a window might not be in sync at all times.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CaptureMouse
  sa: SDL_GetMouseState
  sa: SDL_GetGlobalMouseState

  </details>

  **C implementation:** [SDL_mouse.c:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1228)

  Source: [SDL_mouse.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-312) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406) · [SDL_mouse.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-347) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b3ba5e3dcfcea516).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGlobalMouseState](https://wiki.libsdl.org/SDL3/SDL_GetGlobalMouseState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L3491)

  Get a list of currently connected mice.

  **Result:** a 0 terminated array of mouse instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetMice`](../../docs/core_catalog/bindings/io.lm2#L3491):**

  ```lm2
  io\input\sdl\GetMice(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this will include any device or virtual driver that includes
  mouse functionality, including some game controllers, KVM switches, etc.
  You should wait for input from a device before you consider it actively in
  use.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMouseNameForID
  sa: SDL_HasMouse

  </details>

  **C implementation:** [SDL_mouse.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-398)

  Source: [SDL_mouse.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-228) · [LMX adapter: io.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3483) · [SDL_mouse.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-249) · [LMX adapter: io.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3483)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9af0af1e71b0efb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMice](https://wiki.libsdl.org/SDL3/SDL_GetMice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2740)

  Get the window which currently has mouse focus.

  **Result:** the window with mouse focus.

  **Call shape [`SDL_GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L2740):**

  ```lm2
  io\input\sdl\GetMouseFocus()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_mouse.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-543)

  Source: [SDL_mouse.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-268) · [LMX adapter: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2726) · [SDL_mouse.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-277) · [LMX adapter: io.lm2:2726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2726)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_17e6fd41e3e61288).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMouseFocus](https://wiki.libsdl.org/SDL3/SDL_GetMouseFocus) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3426)

  Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.

  **Result:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Call shape [`SDL_GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L3426):**

  ```lm2
  io\input\sdl\GetMouseState(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns the cached synchronous state as SDL understands it
  from the last pump of the event queue.

  To query the platform for immediate asynchronous state, use
  SDL_GetGlobalMouseState.

  Passing non-NULL pointers to `x` or `y` will write the destination with
  respective x or y coordinates relative to the focused window.

  In Relative Mode, the SDL-cursor's position usually contradicts the
  platform-cursor's position as manually calculated from
  SDL_GetGlobalMouseState() and SDL_GetWindowPosition.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGlobalMouseState
  sa: SDL_GetRelativeMouseState

  </details>

  **C implementation:** [SDL_mouse.c:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1200)

  Source: [SDL_mouse.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-279) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406) · [SDL_mouse.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-310) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5860432ed39cff35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMouseState](https://wiki.libsdl.org/SDL3/SDL_GetMouseState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3434)

  Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.

  **Result:** a 32-bit bitmask of the button state that can be bitwise-compared
  against the SDL_BUTTON_MASK(X) macro.

  **Call shape [`SDL_GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L3434):**

  ```lm2
  io\input\sdl\GetRelativeMouseState(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns the cached synchronous state as SDL understands it
  from the last pump of the event queue.

  To query the platform for immediate asynchronous state, use
  SDL_GetGlobalMouseState.

  Passing non-NULL pointers to `x` or `y` will write the destination with
  respective x or y deltas accumulated since the last call to this function
  (or since event initialization).

  This function is useful for reducing overhead by processing relative mouse
  inputs in one go per-frame instead of individually per-event, at the
  expense of losing the order between events within the frame (e.g. quickly
  pressing and releasing a button within the same frame).

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMouseState
  sa: SDL_GetGlobalMouseState

  </details>

  **C implementation:** [SDL_mouse.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1213)

  Source: [SDL_mouse.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-349) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406) · [SDL_mouse.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-382) · [LMX adapter: io.lm2:3406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4287e808bf873bf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRelativeMouseState](https://wiki.libsdl.org/SDL3/SDL_GetRelativeMouseState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3349)

  Query whether relative mouse mode is enabled for a window.

  **Result:** true if relative mode is enabled for a window or false otherwise.

  **Call shape [`SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L3349):**

  ```lm2
  io\input\sdl\GetWindowRelativeMouseMode(input_window)
  ```

  <a id="worked-capi_ea8cb65139f5e9b1"></a>
  **LMX example · `SDL_GetWindowRelativeMouseMode`**

  Record the answer from `GetWindowRelativeMouseMode` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\GetWindowRelativeMouseMode(window)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowRelativeMouseMode

  </details>

  **C implementation:** [SDL_video.c:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4165)

  Source: [SDL_mouse.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-478) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335) · [SDL_mouse.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-490) · [LMX adapter: io.lm2:3335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea8cb65139f5e9b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowRelativeMouseMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowRelativeMouseMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Instance_id is the SDL_MouseID of the mouse whose name is requested.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1237)

  Get the name of a mouse.

  **Result:** the name of the selected mouse, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1237):**

  ```lm2
  io\input\sdl\GetMouseNameForID(input_instance_id)
  ```

  <a id="worked-capi_3f79a00a7a5e2320"></a>
  **LMX example · `SDL_GetMouseNameForID`**

  Save the address returned by `GetMouseNameForID` and check it before accessing the data.

  ```lm2
  const: address :@char io\input\sdl\GetMouseNameForID(instance_id)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function returns "" if the mouse doesn't have a name.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMice

  </details>

  **C implementation:** [SDL_mouse.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-422)

  Source: [SDL_mouse.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-251) · [LMX adapter: io.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1230) · [SDL_mouse.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-266) · [LMX adapter: io.lm2:1230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1230)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f79a00a7a5e2320).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMouseNameForID](https://wiki.libsdl.org/SDL3/SDL_GetMouseNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

No arguments. IsMouseHaptic checks haptic support; OpenHapticFromMouse opens the device for controlling mouse effects.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2675)

  Query whether or not the current mouse has haptic capabilities.

  **Result:** true if the mouse is haptic or false if it isn't.

  **Call shape [`SDL_IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L2675):**

  ```lm2
  io\input\sdl\IsMouseHaptic()
  ```

  <a id="worked-capi_cdba7ce382addab6"></a>
  **LMX example · `SDL_IsMouseHaptic`**

  Record the answer from `IsMouseHaptic` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\IsMouseHaptic()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenHapticFromMouse

  </details>

  **C implementation:** [SDL_haptic.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-281)

  Source: [SDL_haptic.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1056) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_haptic.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1065) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cdba7ce382addab6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsMouseHaptic](https://wiki.libsdl.org/SDL3/SDL_IsMouseHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2723)

  Try to open a haptic device from the current mouse.

  **Result:** the haptic device identifier or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L2723):**

  ```lm2
  io\input\sdl\OpenHapticFromMouse()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseHaptic
  sa: SDL_IsMouseHaptic

  </details>

  **C implementation:** [SDL_haptic.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-289)

  Source: [SDL_haptic.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1067) · [LMX adapter: io.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2716) · [SDL_haptic.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1078) · [LMX adapter: io.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bb0ae4a57a276b22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenHapticFromMouse](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromMouse) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `cursor` | The cursor made current by SetCursor. |
| `window`, `enabled` | Window selects a window; enabled switches relative mouse mode on or off. |
| `callback`, `userdata` | Callback transforms relative mouse motion and receives userdata; NULL restores the default transform. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2790)

  Set the active cursor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetCursor`](../../docs/core_catalog/bindings/io.lm2#L2790):**

  ```lm2
  io\input\sdl\SetCursor(input_cursor)
  ```

  <a id="worked-capi_b18f37ac420274a8"></a>
  **LMX example · `SDL_SetCursor`**

  Record the answer from `SetCursor` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\SetCursor(cursor)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the currently active cursor to the specified one. If the
  cursor is currently visible, the change will be immediately represented on
  the display. SDL_SetCursor(NULL) can be used to force cursor redraw, if
  this is desired for any reason.

  SDL_SetCursor(NULL) can be used to force the cursor redraw,
  if this is desired for any reason.  This is used when setting
  the video mode and when the SDL window gains the mouse focus.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCursor

  </details>

  **C implementation:** [SDL_mouse.c:1829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1829)

  Source: [SDL_mouse.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1825) · [SDL_mouse.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-692) · [LMX adapter: io.lm2:2783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b18f37ac420274a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetCursor](https://wiki.libsdl.org/SDL3/SDL_SetCursor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1593)

  Set a user-defined function by which to transform relative mouse inputs.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L1593):**

  ```lm2
  io\input\sdl\SetRelativeMouseTransform(input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This overrides the relative system scale and relative speed scale hints.
  Should be called prior to enabling relative mouse mode, fails otherwise.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_mouse.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_mouse.c&lang=en#line-1189)

  Source: [SDL_mouse.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-432) · [LMX adapter: io.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1583) · [SDL_mouse.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-448) · [LMX adapter: io.lm2:1583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1583)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5958eb8d683252e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer mouse](https://en.wikipedia.org/wiki/Computer_mouse) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetRelativeMouseTransform](https://wiki.libsdl.org/SDL3/SDL_SetRelativeMouseTransform) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2501)

  Set relative mouse mode for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2501):**

  ```lm2
  io\input\sdl\SetWindowRelativeMouseMode(input_window input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  While the window has focus and relative mouse mode is enabled, the cursor
  is hidden, the mouse position is constrained to the window, and SDL will
  report continuous relative mouse motion even if the mouse is at the edge of
  the window.

  If you'd like to keep the mouse position fixed while in relative mode you
  can use SDL_SetWindowMouseRect(). If you'd like the cursor to be at a
  specific location when relative mode ends, you should use
  SDL_WarpMouseInWindow() before disabling relative mode.

  This function will flush any pending mouse motion for this window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowRelativeMouseMode

  </details>

  **C implementation:** [SDL_video.c:4134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4134)

  Source: [SDL_mouse.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-450) · [LMX adapter: io.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2492) · [SDL_mouse.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_mouse.h&lang=en#line-476) · [LMX adapter: io.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2492)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8b53cc282b2de6a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowRelativeMouseMode](https://wiki.libsdl.org/SDL3/SDL_SetWindowRelativeMouseMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1372)

  Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.

  **Result:** 1 if a new mapping is added, 0 if an existing mapping is updated,
  -1 on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1372):**

  ```lm2
  io\input\sdl\AddGamepadMapping(input_mapping)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The mapping string has the format "GUID,name,mapping", where GUID is the
  string value from SDL_GUIDToString(), name is the human readable string for
  the device and mappings are gamepad mappings to joystick ones. Under
  Windows there is a reserved GUID of "xinput" that covers all XInput
  devices. The mapping format for joystick is:

  - `bX`: a joystick button, index X
  - `hX.Y`: hat X with value Y
  - `aX`: axis X of the joystick

  Buttons can be used as a gamepad axes and vice versa.

  If a device with this GUID is already plugged in, SDL will generate an
  SDL_EVENT_GAMEPAD_ADDED event.

  This string shows an example of a valid mapping for a gamepad:

  ```c
  "341a3608000000000000504944564944,Afterglow PS3 Controller,a:b1,b:b2,y:b3,x:b0,start:b9,guide:b12,back:b8,dpup:h0.1,dpleft:h0.8,dpdown:h0.4,dpright:h0.2,leftshoulder:b4,rightshoulder:b5,leftstick:b10,rightstick:b11,leftx:a0,lefty:a1,rightx:a2,righty:a3,lefttrigger:b6,righttrigger:b7"
  ```

  Add or update an entry into the Mappings Database

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddGamepadMappingsFromFile
  sa: SDL_AddGamepadMappingsFromIO
  sa: SDL_GetGamepadMapping
  sa: SDL_GetGamepadMappingForGUID
  sa: SDL_HINT_GAMECONTROLLERCONFIG
  sa: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  sa: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **C implementation:** [SDL_gamepad.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2727)

  Source: [SDL_gamepad.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2724) · [SDL_gamepad.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-306) · [LMX adapter: io.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_83bde5aa130dcfb5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMapping) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1360)

  Load a set of gamepad mappings from a file.

  **Result:** the number of mappings added or -1 on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1360):**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromFile(input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can call this function several times, if needed, to load different
  database files.

  If a new mapping is loaded for an already known gamepad GUID, the later
  version will overwrite the one currently loaded.

  Any new mappings for already plugged in controllers will generate
  SDL_EVENT_GAMEPAD_ADDED events.

  Mappings not belonging to the current platform or with no platform field
  specified will be ignored (i.e. mappings for Linux will be ignored in
  Windows, etc).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  sa: SDL_AddGamepadMappingsFromIO
  sa: SDL_GetGamepadMapping
  sa: SDL_GetGamepadMappingForGUID
  sa: SDL_HINT_GAMECONTROLLERCONFIG
  sa: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  sa: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **C implementation:** [SDL_gamepad.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2461)

  Source: [SDL_gamepad.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-389) · [LMX adapter: io.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1353) · [SDL_gamepad.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-421) · [LMX adapter: io.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a79610f93b8f855).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddGamepadMappingsFromFile](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2168)

  Load a set of gamepad mappings from an SDL_IOStream.

  **Result:** the number of mappings added or -1 on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L2168):**

  ```lm2
  io\input\sdl\AddGamepadMappingsFromIO(input_src input_closeio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can call this function several times, if needed, to load different
  database files.

  If a new mapping is loaded for an already known gamepad GUID, the later
  version will overwrite the one currently loaded.

  Any new mappings for already plugged in controllers will generate
  SDL_EVENT_GAMEPAD_ADDED events.

  Mappings not belonging to the current platform or with no platform field
  specified will be ignored (i.e. mappings for Linux will be ignored in
  Windows, etc).

  This function will load the text database entirely in memory before
  processing it, so take this into consideration if you are in a memory
  constrained environment.

  Add or update an entry into the Mappings Database

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  sa: SDL_AddGamepadMappingsFromFile
  sa: SDL_GetGamepadMapping
  sa: SDL_GetGamepadMappingForGUID
  sa: SDL_HINT_GAMECONTROLLERCONFIG
  sa: SDL_HINT_GAMECONTROLLERCONFIG_FILE
  sa: SDL_EVENT_GAMEPAD_ADDED

  </details>

  **C implementation:** [SDL_gamepad.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2409)

  Source: [SDL_gamepad.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2406) · [SDL_gamepad.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-349) · [LMX adapter: io.lm2:2159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56e7fb9e58c47b1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddGamepadMappingsFromIO](https://wiki.libsdl.org/SDL3/SDL_AddGamepadMappingsFromIO) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2004)

  Get the SDL joystick layer bindings for a gamepad.

  **Result:** a NULL terminated array of pointers to bindings or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L2004):**

  ```lm2
  io\input\sdl\GetGamepadBindings(input_gamepad input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the SDL joystick layer bindings for this gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4229)

  Source: [SDL_gamepad.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4226) · [SDL_gamepad.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1125) · [LMX adapter: io.lm2:1994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1994)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b797b0b7f493e5a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadBindings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadBindings) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3004)

  Get the current mapping of a gamepad.

  **Result:** a string that has the gamepad's mapping or NULL if no mapping is
  available; call SDL_GetError() for more information. This should
  be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L3004):**

  ```lm2
  io\input\sdl\GetGamepadMapping(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Details about mappings are discussed with SDL_AddGamepadMapping().

  Get the mapping string for this device

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  sa: SDL_GetGamepadMappingForID
  sa: SDL_GetGamepadMappingForGUID
  sa: SDL_SetGamepadMapping

  </details>

  **C implementation:** [SDL_gamepad.c:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2896)

  Source: [SDL_gamepad.c:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2893) · [SDL_gamepad.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-470) · [LMX adapter: io.lm2:2996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1fe038ec07478b38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMapping) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L891)

  Get the gamepad mapping string for a given GUID.

  **Result:** a mapping string or NULL on failure; call SDL_GetError() for more
  information. This should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L891):**

  ```lm2
  io\input\sdl\GetGamepadMappingForGUID(input_guid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the mapping string for this GUID

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID
  sa: SDL_GetJoystickGUID

  </details>

  **C implementation:** [SDL_gamepad.c:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2874)

  Source: [SDL_gamepad.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2871) · [SDL_gamepad.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-453) · [LMX adapter: io.lm2:883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-883)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a3b5e18172586a3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadMappingForGUID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForGUID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L1191)

  Get the mapping of a gamepad.

  **Result:** the mapping string. Returns NULL if no mapping is available. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L1191):**

  ```lm2
  io\input\sdl\GetGamepadMappingForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepads
  sa: SDL_GetGamepadMapping

  </details>

  **C implementation:** [SDL_gamepad.c:3186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3186)

  Source: [SDL_gamepad.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-722) · [LMX adapter: io.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1183) · [SDL_gamepad.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-738) · [LMX adapter: io.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d92922e73eeb63b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadMappingForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappingForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3515)

  Get the current gamepad mappings.

  **Result:** an array of the mapping strings, NULL-terminated, or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L3515):**

  ```lm2
  io\input\sdl\GetGamepadMappings(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2795)

  Source: [SDL_gamepad.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-437) · [LMX adapter: io.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3507) · [SDL_gamepad.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-451) · [LMX adapter: io.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0fa49ee585e253f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_GetGamepadMappings) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2689)

  Reinitialize the SDL mapping database to its initial state.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L2689):**

  ```lm2
  io\input\sdl\ReloadGamepadMappings()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will generate gamepad events as needed if device mappings change.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:2470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2470)

  Source: [SDL_gamepad.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-423) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_gamepad.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-435) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f229890880a27a80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReloadGamepadMappings](https://wiki.libsdl.org/SDL3/SDL_ReloadGamepadMappings) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1563)

  Set the current mapping of a joystick or gamepad.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1563):**

  ```lm2
  io\input\sdl\SetGamepadMapping(input_instance_id input_mapping)
  ```

  <a id="worked-capi_47b98ec99688f664"></a>
  **LMX example · `SDL_SetGamepadMapping`**

  Record the answer from `SetGamepadMapping` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\SetGamepadMapping(instance_id mapping)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Details about mappings are discussed with SDL_AddGamepadMapping().

  Set the mapping string for this device

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddGamepadMapping
  sa: SDL_GetGamepadMapping

  </details>

  **C implementation:** [SDL_gamepad.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2914)

  Source: [SDL_gamepad.c:2911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-2911) · [SDL_gamepad.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-491) · [LMX adapter: io.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_47b98ec99688f664).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetGamepadMapping](https://wiki.libsdl.org/SDL3/SDL_SetGamepadMapping) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `desc` | The virtual-joystick description: controls and device handlers for AttachVirtualJoystick. |
| `instance_id` | A device ID for detaching a virtual joystick or checking its kind. |
| `gamepad`, `joystick` | The open device whose connection is checked by Connected. |

Has*/EventsEnabled query device presence and event enablement; Update* refreshes state. LockJoysticks/UnlockJoysticks form a paired joystick-access lock. These operations take no arguments.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3401)

  Attach a new virtual joystick.

  **Result:** the joystick instance ID, or 0 on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L3401):**

  ```lm2
  io\input\sdl\AttachVirtualJoystick(input_desc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Apps can create virtual joysticks, that exist without hardware directly
  backing them, and have program-supplied inputs. Once attached, a virtual
  joystick looks like any other joystick that SDL can access. These can be
  used to make other things look like joysticks, or provide pre-recorded
  input, etc.

  Once attached, the app can send joystick inputs to the new virtual joystick
  using SDL_SetJoystickVirtualAxis(), etc.

  When no longer needed, the virtual joystick can be removed by calling
  SDL_DetachVirtualJoystick().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DetachVirtualJoystick
  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualTouchpad
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1478)

  Source: [SDL_joystick.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-508) · [LMX adapter: io.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3394) · [SDL_joystick.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-539) · [LMX adapter: io.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3394)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_63e363e39d75d35a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AttachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_AttachVirtualJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1126)

  Detach a virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1126):**

  ```lm2
  io\input\sdl\DetachVirtualJoystick(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AttachVirtualJoystick

  </details>

  **C implementation:** [SDL_joystick.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1493)

  Source: [SDL_joystick.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-541) · [LMX adapter: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1119) · [SDL_joystick.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-555) · [LMX adapter: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0739d246355a0b6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DetachVirtualJoystick](https://wiki.libsdl.org/SDL3/SDL_DetachVirtualJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L2981)

  Check if a gamepad has been opened and is currently connected.

  **Result:** true if the gamepad has been opened and is currently connected, or
  false if not.

  0 if not plugged in, 1 if still present.

  **Call shape [`SDL_GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L2981):**

  ```lm2
  io\input\sdl\GamepadConnected(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return if the gamepad in question is currently attached to the system,

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4159)

  Source: [SDL_gamepad.c:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4155) · [SDL_gamepad.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1056) · [LMX adapter: io.lm2:2973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2973)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90fa50de0a477687).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadConnected](https://wiki.libsdl.org/SDL3/SDL_GamepadConnected) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2626)

  Query the state of gamepad event processing.

  **Result:** true if gamepad events are being processed, false otherwise.

  **Call shape [`SDL_GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2626):**

  ```lm2
  io\input\sdl\GamepadEventsEnabled()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If gamepad events are disabled, you must call SDL_UpdateGamepads() yourself
  and check the state of the gamepad when you want gamepad information.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetGamepadEventsEnabled

  </details>

  **C implementation:** [SDL_gamepad.c:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4485)

  Source: [SDL_gamepad.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1109) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_gamepad.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1123) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_19fbb77aefd90b2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadEventsEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2633)

  Return whether a gamepad is currently connected.

  **Result:** true if a gamepad is connected, false otherwise.

  **Call shape [`SDL_HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L2633):**

  ```lm2
  io\input\sdl\HasGamepad()
  ```

  <a id="worked-capi_22a16fe1820bb5ff"></a>
  **LMX example · `SDL_HasGamepad`**

  Record the answer from `HasGamepad` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasGamepad()
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3055)

  Source: [SDL_gamepad.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-511) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_gamepad.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-522) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_22a16fe1820bb5ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasGamepad](https://wiki.libsdl.org/SDL3/SDL_HasGamepad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2640)

  Return whether a joystick is currently connected.

  **Result:** true if a joystick is connected, false otherwise.

  **Call shape [`SDL_HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L2640):**

  ```lm2
  io\input\sdl\HasJoystick()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-923)

  Source: [SDL_joystick.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-201) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_joystick.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-212) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30dbd3d72992f13a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasJoystick](https://wiki.libsdl.org/SDL3/SDL_HasJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L1134)

  Check if the given joystick is supported by the gamepad interface.

  **Result:** true if the given joystick is supported by the gamepad interface,
  false if it isn't or it's an invalid index.

  **Call shape [`SDL_IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L1134):**

  ```lm2
  io\input\sdl\IsGamepad(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return true if the joystick at this device index is a supported gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoysticks
  sa: SDL_OpenGamepad

  </details>

  **C implementation:** [SDL_gamepad.c:3228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3228)

  Source: [SDL_gamepad.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3225) · [SDL_gamepad.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-542) · [LMX adapter: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_32605296ba0162c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsGamepad](https://wiki.libsdl.org/SDL3/SDL_IsGamepad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L1141)

  Query whether or not a joystick is virtual.

  **Result:** true if the joystick is virtual, false otherwise.

  **Call shape [`SDL_IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L1141):**

  ```lm2
  io\input\sdl\IsJoystickVirtual(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1507)

  Source: [SDL_joystick.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-557) · [LMX adapter: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1119) · [SDL_joystick.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-567) · [LMX adapter: io.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1119)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e0d1ab03b47d382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsJoystickVirtual](https://wiki.libsdl.org/SDL3/SDL_IsJoystickVirtual) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3309)

  Get the status of a specified joystick.

  **Result:** true if the joystick has been opened, false if it has not; call
  SDL_GetError() for more information.

  false if not plugged in, true if still present.

  **Call shape [`SDL_JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L3309):**

  ```lm2
  io\input\sdl\JoystickConnected(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return if the joystick in question is currently attached to the system,

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1872)

  Source: [SDL_joystick.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1868) · [SDL_joystick.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-974) · [LMX adapter: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc91aa5308943b50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_JoystickConnected](https://wiki.libsdl.org/SDL3/SDL_JoystickConnected) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2682)

  Query the state of joystick event processing.

  **Result:** true if joystick events are being processed, false otherwise.

  **Call shape [`SDL_JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2682):**

  ```lm2
  io\input\sdl\JoystickEventsEnabled()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If joystick events are disabled, you must call SDL_UpdateJoysticks()
  yourself and check the state of the joystick when you want joystick
  information.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickEventsEnabled

  </details>

  **C implementation:** [SDL_joystick.c:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2846)

  Source: [SDL_joystick.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1099) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612) · [SDL_joystick.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1114) · [LMX adapter: io.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14d75c7fa35f8b75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_JoystickEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_JoystickEventsEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2748)

  Locking for atomic access to the joystick API.

  **Call shape [`SDL_LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2748):**

  ```lm2
  io\input\sdl\LockJoysticks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The SDL joystick functions are thread-safe, however you can lock the
  joysticks while processing to guarantee that the joystick list won't change
  and joystick and gamepad events will not be delivered.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-657)

  Source: [SDL_joystick.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-178) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743) · [SDL_joystick.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-189) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_14164905d7de74ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_LockJoysticks](https://wiki.libsdl.org/SDL3/SDL_LockJoysticks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2766)

  Unlocking for atomic access to the joystick API.

  **Call shape [`SDL_UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2766):**

  ```lm2
  io\input\sdl\UnlockJoysticks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This should be called from the same thread that called
  SDL_LockJoysticks().

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-666)

  Source: [SDL_joystick.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-191) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743) · [SDL_joystick.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-199) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_feaa4c7e0fdb9850).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UnlockJoysticks](https://wiki.libsdl.org/SDL3/SDL_UnlockJoysticks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2772)

  Manually pump gamepad updates if not using the loop.

  **Call shape [`SDL_UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2772):**

  ```lm2
  io\input\sdl\UpdateGamepads()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is called automatically by the event loop if events are
  enabled. Under such circumstances, it will not be necessary to call this
  function.

  Manually pump for gamepad updates.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:3408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3408)

  Source: [SDL_gamepad.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3405) · [SDL_gamepad.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1141) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8685352cb8a52d0a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateGamepads](https://wiki.libsdl.org/SDL3/SDL_UpdateGamepads) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2778)

  Update the current state of the open joysticks.

  **Call shape [`SDL_UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2778):**

  ```lm2
  io\input\sdl\UpdateJoysticks()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is called automatically by the event loop if any joystick events are
  enabled.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2741)

  Source: [SDL_joystick.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1116) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743) · [SDL_joystick.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1126) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ef989e4fb0784ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateJoysticks](https://wiki.libsdl.org/SDL3/SDL_UpdateJoysticks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Gamepad or joystick is the open device closed by the corresponding function.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3013)

  Close a gamepad previously opened with SDL_OpenGamepad().

  **Call shape [`SDL_CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L3013):**

  ```lm2
  io\input\sdl\CloseGamepad(input_gamepad)
  ```

  <a id="worked-capi_1b6588c4d04638ee"></a>
  **LMX example · `SDL_CloseGamepad`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      io\input\sdl\CloseGamepad(gamepad)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `CloseGamepad`.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenGamepad

  </details>

  **C implementation:** [SDL_gamepad.c:4303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4303)

  Source: [SDL_gamepad.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1605) · [LMX adapter: io.lm2:3008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3008) · [SDL_gamepad.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1617) · [LMX adapter: io.lm2:3008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b6588c4d04638ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseGamepad](https://wiki.libsdl.org/SDL3/SDL_CloseGamepad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3330)

  Close a joystick previously opened with SDL_OpenJoystick().

  **Call shape [`SDL_CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L3330):**

  ```lm2
  io\input\sdl\CloseJoystick(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Close a joystick previously opened with SDL_OpenJoystick()

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenJoystick

  </details>

  **C implementation:** [SDL_joystick.c:2178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2178)

  Source: [SDL_joystick.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2175) · [SDL_joystick.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1329) · [LMX adapter: io.lm2:3325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc5725e5472f41c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseJoystick](https://wiki.libsdl.org/SDL3/SDL_CloseJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Axes and directional controls

An axis, ball or hat value describes the current position of that input control.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device to read; SetJoystickVirtual* takes a virtual joystick. |
| `axis`, `str`, `ball`, `hat` | Gamepad axis is an SDL_GamepadAxis; joystick axis is a zero-based index. Ball and hat also use indices. Str is an axis name for string conversion. |
| `state`, `dx`, `dy` | Outputs: the initial axis value in state or relative trackball motion in dx/dy. |
| `value`, `xrel`, `yrel` | Virtual-device inputs: value sets a Sint16 axis value or an SDL_HAT_* mask; xrel/yrel supplies relative trackball motion. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1756)

  Query whether a gamepad has a given axis.

  **Result:** true if the gamepad has this axis, false otherwise.

  **Call shape [`SDL_GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L1756):**

  ```lm2
  io\input\sdl\GamepadHasAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This merely reports whether the gamepad's mapping defined this axis, as
  that is all the information SDL has about the physical device.

  Return whether a gamepad has a given axis

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadHasButton
  sa: SDL_GetGamepadAxis

  </details>

  **C implementation:** [SDL_gamepad.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3417)

  Source: [SDL_gamepad.c:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3414) · [SDL_gamepad.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1230) · [LMX adapter: io.lm2:1747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9702b01ab60dcc28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadHasAxis](https://wiki.libsdl.org/SDL3/SDL_GamepadHasAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1743)

  Return the sfSymbolsName for a given axis on a gamepad on Apple platforms.

  **Result:** the sfSymbolsName or NULL if the name can't be found.

  **Call shape [`SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L1743):**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadAppleSFSymbolsNameForButton

  </details>

  **C implementation:** [SDL_gamepad.c:4535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4535)

  Source: [SDL_gamepad.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1635) · [LMX adapter: io.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1734) · [SDL_gamepad.h:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1648) · [LMX adapter: io.lm2:1734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1734)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_650fbe8c8c54c1df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadAppleSFSymbolsNameForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1730)

  Get the current state of an axis control on a gamepad.

  **Result:** axis state.

  **Call shape [`SDL_GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L1730):**

  ```lm2
  io\input\sdl\GetGamepadAxis(input_gamepad input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The axis indices start at index 0.

  For thumbsticks, the state is a value ranging from -32768 (up/left) to
  32767 (down/right).

  Triggers range from 0 when released to 32767 when fully pressed, and never
  return a negative value. Note that this differs from the value reported by
  the lower-level SDL_GetJoystickAxis(), which normally uses the full range.

  Note that for invalid gamepads or axes, this will return 0. Zero is also a
  valid value in normal operation; usually it means a centered axis.

  Get the current state of an axis control on a gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadHasAxis
  sa: SDL_GetGamepadButton

  </details>

  **C implementation:** [SDL_gamepad.c:3443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3443)

  Source: [SDL_gamepad.c:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3440) · [SDL_gamepad.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1249) · [LMX adapter: io.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1721)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7f3602766e462e9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1407)

  Convert a string into SDL_GamepadAxis enum.

  **Result:** the SDL_GamepadAxis enum corresponding to the input string, or
  `SDL_GAMEPAD_AXIS_INVALID` if no match was found.

  **Call shape [`SDL_GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L1407):**

  ```lm2
  io\input\sdl\GetGamepadAxisFromString(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is called internally to translate SDL_Gamepad mapping strings
  for the underlying joystick device into the consistent SDL_Gamepad mapping.
  You do not normally need to call this function unless you are parsing
  SDL_Gamepad mappings in your own code.

  Note specially that "righttrigger" and "lefttrigger" map to
  `SDL_GAMEPAD_AXIS_RIGHT_TRIGGER` and `SDL_GAMEPAD_AXIS_LEFT_TRIGGER`,
  respectively.

  convert a string to its enum equivalent

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadStringForAxis

  </details>

  **C implementation:** [SDL_gamepad.c:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1546)

  Source: [SDL_gamepad.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1543) · [SDL_gamepad.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1190) · [LMX adapter: io.lm2:1399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1399)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e575e86796f9b576).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadAxisFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAxisFromString) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L904)

  Convert from an SDL_GamepadAxis enum to a string.

  **Result:** a string for the given axis, or NULL if an invalid axis is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Call shape [`SDL_GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L904):**

  ```lm2
  io\input\sdl\GetGamepadStringForAxis(input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert an enum to its string equivalent

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadAxisFromString

  </details>

  **C implementation:** [SDL_gamepad.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1569)

  Source: [SDL_gamepad.c:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1566) · [SDL_gamepad.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1214) · [LMX adapter: io.lm2:896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-896)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d1af9e218a67b68).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadStringForAxis](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2268)

  Get the current state of an axis control on a joystick.

  **Result:** a 16-bit signed integer representing the current position of the
  axis or 0 on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L2268):**

  ```lm2
  io\input\sdl\GetJoystickAxis(input_joystick input_axis)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL makes no promises about what part of the joystick any given axis refers
  to. Your game should have some sort of configuration UI to let users
  specify what each axis should be bound to. Alternately, SDL's higher-level
  Game Controller API makes a great effort to apply order to this lower-level
  interface, so you know that a specific axis is the "left thumb stick," etc.

  The value returned by SDL_GetJoystickAxis() is a signed integer (-32768 to
  32767) representing the current position of the axis. It may be necessary
  to impose certain tolerances on these values to account for jitter.

  Get the current state of an axis control on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumJoystickAxes

  </details>

  **C implementation:** [SDL_joystick.c:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1747)

  Source: [SDL_joystick.c:1744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1744) · [SDL_joystick.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1128) · [LMX adapter: io.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3647f0463996ebc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickAxis](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2412)

  Get the initial state of an axis control on a joystick.

  **Result:** true if this axis has any initial value, or false if not.

  **Call shape [`SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L2412):**

  ```lm2
  io\input\sdl\GetJoystickAxisInitialState(input_joystick input_axis input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The state is a value ranging from -32768 to 32767.

  The axis indices start at index 0.

  Get the initial state of an axis control on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1770)

  Source: [SDL_joystick.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1767) · [SDL_joystick.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1154) · [LMX adapter: io.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5e0a4d9d621aa86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickAxisInitialState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickAxisInitialState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2429)

  Get the ball axis change since the last poll.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L2429):**

  ```lm2
  io\input\sdl\GetJoystickBall(input_joystick input_ball input_dx input_dy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Trackballs can only return relative motion since the last call to
  SDL_GetJoystickBall(), these motion deltas are placed into `dx` and `dy`.

  Most joysticks do not have trackballs.

  Get the ball axis change since the last poll

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumJoystickBalls

  </details>

  **C implementation:** [SDL_joystick.c:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1819)

  Source: [SDL_joystick.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1816) · [SDL_joystick.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1172) · [LMX adapter: io.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f06f14dbf961ea09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickBall](https://wiki.libsdl.org/SDL3/SDL_GetJoystickBall) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2294)

  Get the current state of a POV hat on a joystick.

  **Result:** the current hat position.

  **Call shape [`SDL_GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L2294):**

  ```lm2
  io\input\sdl\GetJoystickHat(input_joystick input_hat)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned value will be one of the `SDL_HAT_*` values.

  Get the current state of a hat on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumJoystickHats

  </details>

  **C implementation:** [SDL_joystick.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1796)

  Source: [SDL_joystick.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1793) · [SDL_joystick.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1195) · [LMX adapter: io.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2285)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d3c553fc93b2d9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickHat](https://wiki.libsdl.org/SDL3/SDL_GetJoystickHat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3276)

  Get the number of trackballs on a joystick.

  **Result:** the number of trackballs on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L3276):**

  ```lm2
  io\input\sdl\GetNumJoystickBalls(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Joystick trackballs have only relative motion events associated with them
  and their state cannot be polled.

  Most joysticks do not have trackballs.

  Get the number of trackballs on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickBall
  sa: SDL_GetNumJoystickAxes
  sa: SDL_GetNumJoystickButtons
  sa: SDL_GetNumJoystickHats

  </details>

  **C implementation:** [SDL_joystick.c:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1711)

  Source: [SDL_joystick.c:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1708) · [SDL_joystick.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1022) · [LMX adapter: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_efafd8df971ddeb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumJoystickBalls](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickBalls) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3290)

  Get the number of POV hats on a joystick.

  **Result:** the number of POV hats on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L3290):**

  ```lm2
  io\input\sdl\GetNumJoystickHats(input_joystick)
  ```

  <a id="worked-capi_9a6b42dd585b9d17"></a>
  **LMX example · `SDL_GetNumJoystickHats`**

  Compare the result of `GetNumJoystickHats` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := io\input\sdl\GetNumJoystickHats(joystick), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Get the number of hats on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickHat
  sa: SDL_GetNumJoystickAxes
  sa: SDL_GetNumJoystickBalls
  sa: SDL_GetNumJoystickButtons

  </details>

  **C implementation:** [SDL_joystick.c:1693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1693)

  Source: [SDL_joystick.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1690) · [SDL_joystick.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1045) · [LMX adapter: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a6b42dd585b9d17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumJoystickHats](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickHats) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2324)

  Set the state of an axis on an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L2324):**

  ```lm2
  io\input\sdl\SetJoystickVirtualAxis(input_joystick input_axis input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  Note that when sending trigger axes, you should scale the value to the full
  range of Sint16. For example, a trigger at rest would have the value of
  `SDL_JOYSTICK_AXIS_MIN`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualTouchpad
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1528)

  Source: [SDL_joystick.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-569) · [LMX adapter: io.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2313) · [SDL_joystick.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-598) · [LMX adapter: io.lm2:2313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ae029f542c4c782c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickVirtualAxis](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualAxis) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2341)

  Generate ball motion on an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L2341):**

  ```lm2
  io\input\sdl\SetJoystickVirtualBall(input_joystick input_ball input_xrel input_yrel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualTouchpad
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1548)

  Source: [SDL_joystick.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-600) · [LMX adapter: io.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2329) · [SDL_joystick.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-626) · [LMX adapter: io.lm2:2329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42603187bc387f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickVirtualBall](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualBall) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2357)

  Set the state of a hat on an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L2357):**

  ```lm2
  io\input\sdl\SetJoystickVirtualHat(input_joystick input_hat input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualTouchpad
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1588)

  Source: [SDL_joystick.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-655) · [LMX adapter: io.lm2:2346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2346) · [SDL_joystick.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-680) · [LMX adapter: io.lm2:2346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5588856a84a6fd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickVirtualHat](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualHat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Buttons and their labels

Functions read button states and associate identifiers with labels.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `button`, `joystick` | The open device and selected button. A gamepad uses SDL_GamepadButton; a joystick uses a zero-based index. |
| `str`, `type` | Str is a button name to convert; type is an SDL_GamepadType used to choose the button label for that controller kind. |
| `down` | New virtual-joystick button state: true is pressed; false is released. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1796)

  Query whether a gamepad has a given button.

  **Result:** true if the gamepad has this button, false otherwise.

  **Call shape [`SDL_GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L1796):**

  ```lm2
  io\input\sdl\GamepadHasButton(input_gamepad input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This merely reports whether the gamepad's mapping defined this button, as
  that is all the information SDL has about the physical device.

  Return whether a gamepad has a given button

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadHasAxis

  </details>

  **C implementation:** [SDL_gamepad.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3512)

  Source: [SDL_gamepad.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3509) · [SDL_gamepad.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1313) · [LMX adapter: io.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aaa8c3d807ac9930).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadHasButton](https://wiki.libsdl.org/SDL3/SDL_GamepadHasButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1783)

  Return the sfSymbolsName for a given button on a gamepad on Apple platforms.

  **Result:** the sfSymbolsName or NULL if the name can't be found.

  **Call shape [`SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L1783):**

  ```lm2
  io\input\sdl\GetGamepadAppleSFSymbolsNameForButton(input_gamepad input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadAppleSFSymbolsNameForAxis

  </details>

  **C implementation:** [SDL_gamepad.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4518)

  Source: [SDL_gamepad.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1619) · [LMX adapter: io.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1774) · [SDL_gamepad.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1633) · [LMX adapter: io.lm2:1774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6c031962e4f6a149).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadAppleSFSymbolsNameForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadAppleSFSymbolsNameForButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1804)

  Get the current state of a button on a gamepad.

  **Result:** true if the button is pressed, false otherwise.

  **Call shape [`SDL_GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L1804):**

  ```lm2
  io\input\sdl\GetGamepadButton(input_gamepad input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the current state of a button on a gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadHasButton
  sa: SDL_GetGamepadAxis

  </details>

  **C implementation:** [SDL_gamepad.c:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3538)

  Source: [SDL_gamepad.c:3535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3535) · [SDL_gamepad.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1331) · [LMX adapter: io.lm2:1787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1787)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_905dba56ea6348ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1419)

  Convert a string into an SDL_GamepadButton enum.

  **Result:** the SDL_GamepadButton enum corresponding to the input string, or
  `SDL_GAMEPAD_BUTTON_INVALID` if no match was found.

  **Call shape [`SDL_GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L1419):**

  ```lm2
  io\input\sdl\GetGamepadButtonFromString(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is called internally to translate SDL_Gamepad mapping strings
  for the underlying joystick device into the consistent SDL_Gamepad mapping.
  You do not normally need to call this function unless you are parsing
  SDL_Gamepad mappings in your own code.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadStringForButton

  </details>

  **C implementation:** [SDL_gamepad.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1650)

  Source: [SDL_gamepad.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1277) · [LMX adapter: io.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1411) · [SDL_gamepad.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1295) · [LMX adapter: io.lm2:1411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce9846cf21edd37c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadButtonFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonFromString) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1770)

  Get the label of a button on a gamepad.

  **Result:** the SDL_GamepadButtonLabel enum corresponding to the button label.

  **Call shape [`SDL_GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L1770):**

  ```lm2
  io\input\sdl\GetGamepadButtonLabel(input_gamepad input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadButtonLabelForType

  </details>

  **C implementation:** [SDL_gamepad.c:3678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3678)

  Source: [SDL_gamepad.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1362) · [LMX adapter: io.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1761) · [SDL_gamepad.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1375) · [LMX adapter: io.lm2:1761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1761)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76d6664bd3d1b885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadButtonLabel](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabel) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1549)

  Get the label of a button on a gamepad.

  **Result:** the SDL_GamepadButtonLabel enum corresponding to the button label.

  **Call shape [`SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1549):**

  ```lm2
  io\input\sdl\GetGamepadButtonLabelForType(input_type input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadButtonLabel

  </details>

  **C implementation:** [SDL_gamepad.c:3670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3670)

  Source: [SDL_gamepad.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1347) · [LMX adapter: io.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1540) · [SDL_gamepad.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1360) · [LMX adapter: io.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2483587abd475b42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadButtonLabelForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadButtonLabelForType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L917)

  Convert from an SDL_GamepadButton enum to a string.

  **Result:** a string for the given button, or NULL if an invalid button is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Call shape [`SDL_GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L917):**

  ```lm2
  io\input\sdl\GetGamepadStringForButton(input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert an enum to its string equivalent

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadButtonFromString

  </details>

  **C implementation:** [SDL_gamepad.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1658)

  Source: [SDL_gamepad.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1655) · [SDL_gamepad.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1297) · [LMX adapter: io.lm2:909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2e6add0efb903fd0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadStringForButton](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2281)

  Get the current state of a button on a joystick.

  **Result:** true if the button is pressed, false otherwise.

  **Call shape [`SDL_GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L2281):**

  ```lm2
  io\input\sdl\GetJoystickButton(input_joystick input_button)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the current state of a button on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumJoystickButtons

  </details>

  **C implementation:** [SDL_joystick.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1849)

  Source: [SDL_joystick.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1846) · [SDL_joystick.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1222) · [LMX adapter: io.lm2:2272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2272)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58b8d4aa4c4e2781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickButton](https://wiki.libsdl.org/SDL3/SDL_GetJoystickButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3283)

  Get the number of buttons on a joystick.

  **Result:** the number of buttons on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L3283):**

  ```lm2
  io\input\sdl\GetNumJoystickButtons(input_joystick)
  ```

  <a id="worked-capi_59a1399cbfa248a7"></a>
  **LMX example · `SDL_GetNumJoystickButtons`**

  Compare the result of `GetNumJoystickButtons` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := io\input\sdl\GetNumJoystickButtons(joystick), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  Get the number of buttons on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickButton
  sa: SDL_GetNumJoystickAxes
  sa: SDL_GetNumJoystickBalls
  sa: SDL_GetNumJoystickHats

  </details>

  **C implementation:** [SDL_joystick.c:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1729)

  Source: [SDL_joystick.c:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1726) · [SDL_joystick.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1063) · [LMX adapter: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59a1399cbfa248a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumJoystickButtons](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickButtons) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2396)

  Set the state of a button on an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L2396):**

  ```lm2
  io\input\sdl\SetJoystickVirtualButton(input_joystick input_button input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualTouchpad
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1568)

  Source: [SDL_joystick.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-628) · [LMX adapter: io.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2385) · [SDL_joystick.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-653) · [LMX adapter: io.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da1440fa7a465195).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickVirtualButton](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualButton) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Sensors and touchpads

Dedicated functions obtain sensor data and touchpad contacts for the selected device.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | The device and SDL_SensorType select a sensor; enabled enables its data reporting. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData writes num_values float values to data. SendJoystickVirtualSensorData reads the array; sensor_timestamp is the reading time in nanoseconds. |
| `touchpad`, `finger` | Touchpad and finger indices select the contact. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger writes contact state; SetJoystickVirtualTouchpad takes new values. X/y are normalized from 0 to 1 from the upper-left corner; pressure supplies pressure and down indicates contact. |

GetGamepadSensorDataRate returns the sensor update frequency in hertz.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1831)

  Return whether a gamepad has a particular sensor.

  **Result:** true if the sensor exists, false otherwise.

  **Call shape [`SDL_GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1831):**

  ```lm2
  io\input\sdl\GamepadHasSensor(input_gamepad input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadSensorData
  sa: SDL_GetGamepadSensorDataRate
  sa: SDL_SetGamepadSensorEnabled

  </details>

  **C implementation:** [SDL_gamepad.c:3778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3778)

  Source: [SDL_gamepad.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1432) · [LMX adapter: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1822) · [SDL_gamepad.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1447) · [LMX adapter: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28e4de42b1d165a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadHasSensor](https://wiki.libsdl.org/SDL3/SDL_GamepadHasSensor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1839)

  Query whether sensor data reporting is enabled for a gamepad.

  **Result:** true if the sensor is enabled, false otherwise.

  **Call shape [`SDL_GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1839):**

  ```lm2
  io\input\sdl\GamepadSensorEnabled(input_gamepad input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Query whether sensor data reporting is enabled for a gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetGamepadSensorEnabled

  </details>

  **C implementation:** [SDL_gamepad.c:3880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3880)

  Source: [SDL_gamepad.c:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3877) · [SDL_gamepad.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1467) · [LMX adapter: io.lm2:1822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c79ba8743591248f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_GamepadSensorEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1873)

  Get the current state of a gamepad sensor.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1873):**

  ```lm2
  io\input\sdl\GetGamepadSensorData(input_gamepad input_type input_data input_num_values)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The number of values and interpretation of the data is sensor dependent.
  See the remarks in SDL_SensorType for details for each type of sensor.

  Get the current state of a gamepad sensor.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:3932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3932)

  Source: [SDL_gamepad.c:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3929) · [SDL_gamepad.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1495) · [LMX adapter: io.lm2:1860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1860)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_054e581a0c38a1e2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadSensorData](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1818)

  Get the data rate (number of events per second) of a gamepad sensor.

  **Result:** the data rate, or 0.0f if the data rate is not available.

  **Call shape [`SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1818):**

  ```lm2
  io\input\sdl\GetGamepadSensorDataRate(input_gamepad input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the data rate of a gamepad sensor.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:3905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3905)

  Source: [SDL_gamepad.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3902) · [SDL_gamepad.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1482) · [LMX adapter: io.lm2:1809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b15bf194634cb1fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadSensorDataRate](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSensorDataRate) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L1989)

  Get the current state of a finger on a touchpad on a gamepad.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L1989):**

  ```lm2
  io\input\sdl\GetGamepadTouchpadFinger(input_gamepad input_touchpad input_finger input_down input_x input_y input_pressure)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumGamepadTouchpadFingers

  </details>

  **C implementation:** [SDL_gamepad.c:3736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3736)

  Source: [SDL_gamepad.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1408) · [LMX adapter: io.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1971) · [SDL_gamepad.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1430) · [LMX adapter: io.lm2:1971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_244404d7a8e73e94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadTouchpadFinger](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTouchpadFinger) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L1966)

  Get the number of supported simultaneous fingers on a touchpad on a game gamepad.

  **Result:** number of supported simultaneous fingers.

  **Call shape [`SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L1966):**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpadFingers(input_gamepad input_touchpad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the number of supported simultaneous fingers on a touchpad on a gamepad.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadTouchpadFinger
  sa: SDL_GetNumGamepadTouchpads

  </details>

  **C implementation:** [SDL_gamepad.c:3715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3715)

  Source: [SDL_gamepad.c:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3712) · [SDL_gamepad.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1391) · [LMX adapter: io.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1957)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_242532cbb9cd3955).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumGamepadTouchpadFingers](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpadFingers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L2969)

  Get the number of touchpads on a gamepad.

  **Result:** number of touchpads.

  **Call shape [`SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L2969):**

  ```lm2
  io\input\sdl\GetNumGamepadTouchpads(input_gamepad)
  ```

  <a id="worked-capi_a02158d3bbeb3ce8"></a>
  **LMX example · `SDL_GetNumGamepadTouchpads`**

  Compare the result of `GetNumGamepadTouchpads` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := io\input\sdl\GetNumGamepadTouchpads(gamepad), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumGamepadTouchpadFingers

  </details>

  **C implementation:** [SDL_gamepad.c:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3696)

  Source: [SDL_gamepad.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1377) · [LMX adapter: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2955) · [SDL_gamepad.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1389) · [LMX adapter: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a02158d3bbeb3ce8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumGamepadTouchpads](https://wiki.libsdl.org/SDL3/SDL_GetNumGamepadTouchpads) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2188)

  Send a sensor update for an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L2188):**

  ```lm2
  io\input\sdl\SendJoystickVirtualSensorData(input_joystick input_type input_sensor_timestamp input_data input_num_values)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualTouchpad

  </details>

  **C implementation:** [SDL_joystick.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1628)

  Source: [SDL_joystick.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-716) · [LMX adapter: io.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2173) · [SDL_joystick.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-744) · [LMX adapter: io.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9c14e2897ae4777e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SendJoystickVirtualSensorData](https://wiki.libsdl.org/SDL3/SDL_SendJoystickVirtualSensorData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1855)

  Set whether data reporting for a gamepad sensor is enabled.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1855):**

  ```lm2
  io\input\sdl\SetGamepadSensorEnabled(input_gamepad input_type input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set whether data reporting for a gamepad sensor is enabled

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadHasSensor
  sa: SDL_GamepadSensorEnabled

  </details>

  **C implementation:** [SDL_gamepad.c:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3803)

  Source: [SDL_gamepad.c:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3800) · [SDL_gamepad.h:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1449) · [LMX adapter: io.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1844)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_788329deab311638).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetGamepadSensorEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadSensorEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2380)

  Set touchpad finger state on an opened virtual joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L2380):**

  ```lm2
  io\input\sdl\SetJoystickVirtualTouchpad(input_joystick input_touchpad input_finger input_down input_x input_y input_pressure)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Please note that values set here will not be applied until the next call to
  SDL_UpdateJoysticks, which can either be called directly, or can be called
  indirectly through various other SDL APIs, including, but not limited to
  the following: SDL_PollEvent, SDL_PumpEvents, SDL_WaitEventTimeout,
  SDL_WaitEvent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickVirtualAxis
  sa: SDL_SetJoystickVirtualButton
  sa: SDL_SetJoystickVirtualBall
  sa: SDL_SetJoystickVirtualHat
  sa: SDL_SetJoystickVirtualSensorData

  </details>

  **C implementation:** [SDL_joystick.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1608)

  Source: [SDL_joystick.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-682) · [LMX adapter: io.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2362) · [SDL_joystick.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-714) · [LMX adapter: io.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3366d9eb5f114afc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickVirtualTouchpad](https://wiki.libsdl.org/SDL3/SDL_SetJoystickVirtualTouchpad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device for querying connection, power, or an associated joystick/Steam handle. |
| `percent` | The output charge percentage; -1 means unknown. |
| `count` | The output number of IDs in the returned device list. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2858)

  Get the connection state of a gamepad.

  **Result:** the connection state on success or
  `SDL_JOYSTICK_CONNECTION_INVALID` on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L2858):**

  ```lm2
  io\input\sdl\GetGamepadConnectionState(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4132)

  Source: [SDL_gamepad.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1020) · [LMX adapter: io.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2850) · [SDL_gamepad.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1032) · [LMX adapter: io.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_930abfdf179803f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetGamepadConnectionState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L2992)

  Get the underlying joystick from a gamepad.

  **Result:** an SDL_Joystick object, or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L2992):**

  ```lm2
  io\input\sdl\GetGamepadJoystick(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will give you a SDL_Joystick object, which allows you to use
  the SDL_Joystick functions with a SDL_Gamepad object. This would be useful
  for getting a joystick's position at any given time, even if it hasn't
  moved (moving it would produce an event, which would have the axis' value).

  The pointer returned is owned by the SDL_Gamepad. You should not call
  SDL_CloseJoystick() on it, for example, since doing so will likely cause
  SDL to crash.

  Get the joystick for this gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4172)

  Source: [SDL_gamepad.c:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4169) · [SDL_gamepad.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1070) · [LMX adapter: io.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2985)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_475c1973e937d7d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadJoystick](https://wiki.libsdl.org/SDL3/SDL_GetGamepadJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2018)

  Get the battery state of a gamepad.

  **Result:** the current battery state.

  **Call shape [`SDL_GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2018):**

  ```lm2
  io\input\sdl\GetGamepadPowerInfo(input_gamepad input_percent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should never take a battery status as absolute truth. Batteries
  (especially failing batteries) are delicate hardware, and the values
  reported here are best estimates based on what that hardware reports. It's
  not uncommon for older batteries to lose stored power much faster than it
  reports, or completely drain when reporting it has 20 percent left, etc.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4142)

  Source: [SDL_gamepad.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1034) · [LMX adapter: io.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2008) · [SDL_gamepad.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1054) · [LMX adapter: io.lm2:2008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_765b74291461a701).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPowerInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2924)

  Get the Steam Input handle of an opened gamepad, if available.

  **Result:** the gamepad handle, or 0 if unavailable.

  **Call shape [`SDL_GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L2924):**

  ```lm2
  io\input\sdl\GetGamepadSteamHandle(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns an InputHandle_t for the gamepad that can be used with Steam Input
  API: https://partner.steamgames.com/doc/api/ISteamInput

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4117)

  Source: [SDL_gamepad.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1005) · [LMX adapter: io.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2917) · [SDL_gamepad.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1018) · [LMX adapter: io.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2917)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_709f4852cdf0f09f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadSteamHandle](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSteamHandle) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3459)

  Get a list of currently connected gamepads.

  **Result:** a 0 terminated array of joystick instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L3459):**

  ```lm2
  io\input\sdl\GetGamepads(input_count)
  ```

  <a id="worked-capi_2b4e49e184404af6"></a>
  **LMX example · `SDL_GetGamepads`**

  Save the address returned by `GetGamepads` and check it before accessing the data.

  ```lm2
  address :@io\input\sdl\SDL_JoystickID io\input\sdl\GetGamepads(count)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasGamepad
  sa: SDL_OpenGamepad

  </details>

  **C implementation:** [SDL_gamepad.c:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3075)

  Source: [SDL_gamepad.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-524) · [LMX adapter: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3451) · [SDL_gamepad.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-540) · [LMX adapter: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2b4e49e184404af6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepads](https://wiki.libsdl.org/SDL3/SDL_GetGamepads) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3157)

  Get the connection state of a joystick.

  **Result:** the connection state on success or
  `SDL_JOYSTICK_CONNECTION_INVALID` on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L3157):**

  ```lm2
  io\input\sdl\GetJoystickConnectionState(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:3708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3708)

  Source: [SDL_joystick.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1342) · [LMX adapter: io.lm2:3149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3149) · [SDL_joystick.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1354) · [LMX adapter: io.lm2:3149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5fec44b4bdd5310).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickConnectionState](https://wiki.libsdl.org/SDL3/SDL_GetJoystickConnectionState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2445)

  Get the battery state of a joystick.

  **Result:** the current battery state or `SDL_POWERSTATE_ERROR` on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2445):**

  ```lm2
  io\input\sdl\GetJoystickPowerInfo(input_joystick input_percent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You should never take a battery status as absolute truth. Batteries
  (especially failing batteries) are delicate hardware, and the values
  reported here are best estimates based on what that hardware reports. It's
  not uncommon for older batteries to lose stored power much faster than it
  reports, or completely drain when reporting it has 20 percent left, etc.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:3723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3723)

  Source: [SDL_joystick.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1356) · [LMX adapter: io.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2434) · [SDL_joystick.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1377) · [LMX adapter: io.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2434)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29eb16cc07134a52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickPowerInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPowerInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3467)

  Get a list of currently connected joysticks.

  **Result:** a 0 terminated array of joystick instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L3467):**

  ```lm2
  io\input\sdl\GetJoysticks(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasJoystick
  sa: SDL_OpenJoystick

  </details>

  **C implementation:** [SDL_joystick.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-942)

  Source: [SDL_joystick.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-214) · [LMX adapter: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3451) · [SDL_joystick.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-230) · [LMX adapter: io.lm2:3451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b99c4141ee2a0cd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoysticks](https://wiki.libsdl.org/SDL3/SDL_GetJoysticks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | The open device or its ID for querying its name, properties and identifiers. |
| `player_index` | The player index: an input when finding a device or assigning its index with Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo decodes the input GUID and writes vendor/product/version/crc16 through output pointers. |
| `type`, `str` | An SDL_GamepadType and its string name for conversion in either direction. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2892)

  Get the firmware version of an opened gamepad, if available.

  **Result:** the gamepad firmware version, or zero if unavailable.

  **Call shape [`SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L2892):**

  ```lm2
  io\input\sdl\GetGamepadFirmwareVersion(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the firmware version isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4096)

  Source: [SDL_gamepad.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-977) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885) · [SDL_gamepad.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-989) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4e813c561acc155).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFirmwareVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L1153)

  Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.

  **Result:** an SDL_Gamepad on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Call shape [`SDL_GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L1153):**

  ```lm2
  io\input\sdl\GetGamepadFromID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the SDL_Gamepad associated with an instance id.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4190)

  Source: [SDL_gamepad.c:4187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4187) · [SDL_gamepad.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-756) · [LMX adapter: io.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2edb10f1eb187275).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadFromID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1468)

  Get the SDL_Gamepad associated with a player index.

  **Result:** the SDL_Gamepad associated with a player index.

  **Call shape [`SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1468):**

  ```lm2
  io\input\sdl\GetGamepadFromPlayerIndex(input_player_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the SDL_Gamepad associated with a player index.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex
  sa: SDL_SetGamepadPlayerIndex

  </details>

  **C implementation:** [SDL_gamepad.c:4210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4210)

  Source: [SDL_gamepad.c:4207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4207) · [SDL_gamepad.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-770) · [LMX adapter: io.lm2:1461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e87fd199f7e5d60c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadFromPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L974)

  Get the implementation-dependent GUID of a gamepad.

  **Result:** the GUID of the selected gamepad. If called on an invalid index,
  this function returns a zero GUID.

  **Call shape [`SDL_GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L974):**

  ```lm2
  io\input\sdl\GetGamepadGUIDForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GUIDToString
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3117)

  Source: [SDL_gamepad.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-611) · [LMX adapter: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-967) · [SDL_gamepad.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-627) · [LMX adapter: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_151518aeb9006597).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadGUIDForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2870)

  Get the instance ID of an opened gamepad.

  **Result:** the instance ID of the specified gamepad on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L2870):**

  ```lm2
  io\input\sdl\GetGamepadID(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3956)

  Source: [SDL_gamepad.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-820) · [LMX adapter: io.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2862) · [SDL_gamepad.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-832) · [LMX adapter: io.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4cbe47f7a6895aeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2936)

  Get the implementation-dependent name for an opened gamepad.

  **Result:** the implementation dependent name for the gamepad, or NULL if
  there is no name or the identifier passed is invalid.

  **Call shape [`SDL_GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L2936):**

  ```lm2
  io\input\sdl\GetGamepadName(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadNameForID

  </details>

  **C implementation:** [SDL_gamepad.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3981)

  Source: [SDL_gamepad.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-834) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928) · [SDL_gamepad.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-848) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9513800b4c9ed4ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadName](https://wiki.libsdl.org/SDL3/SDL_GetGamepadName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L1073)

  Get the implementation dependent name of a gamepad.

  **Result:** the name of the selected gamepad. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L1073):**

  ```lm2
  io\input\sdl\GetGamepadNameForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadName
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3096)

  Source: [SDL_gamepad.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-558) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065) · [SDL_gamepad.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-574) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cbbb24af3389397).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadNameForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L2944)

  Get the implementation-dependent path for an opened gamepad.

  **Result:** the implementation dependent path for the gamepad, or NULL if
  there is no path or the identifier passed is invalid.

  **Call shape [`SDL_GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L2944):**

  ```lm2
  io\input\sdl\GetGamepadPath(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadPathForID

  </details>

  **C implementation:** [SDL_gamepad.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4001)

  Source: [SDL_gamepad.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-850) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928) · [SDL_gamepad.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-864) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_41292a49dd4520c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadPath](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L1081)

  Get the implementation dependent path of a gamepad.

  **Result:** the path of the selected gamepad. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L1081):**

  ```lm2
  io\input\sdl\GetGamepadPathForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadPath
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3107)

  Source: [SDL_gamepad.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-576) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065) · [SDL_gamepad.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-592) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1408e538a5e2ca87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadPathForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPathForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2962)

  Get the player index of an opened gamepad.

  **Result:** the player index for gamepad, or -1 if it's not available.

  **Call shape [`SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2962):**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndex(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For XInput gamepads this returns the XInput user index.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetGamepadPlayerIndex

  </details>

  **C implementation:** [SDL_gamepad.c:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4042)

  Source: [SDL_gamepad.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-896) · [LMX adapter: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2955) · [SDL_gamepad.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-910) · [LMX adapter: io.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_726b475d4a6986ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1108)

  Get the player index of a gamepad.

  **Result:** the player index of a gamepad, or -1 if it's not available.

  **Call shape [`SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1108):**

  ```lm2
  io\input\sdl\GetGamepadPlayerIndexForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3112)

  Source: [SDL_gamepad.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-594) · [LMX adapter: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1101) · [SDL_gamepad.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-609) · [LMX adapter: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_028c2d1ce4f9c813).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadPlayerIndexForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2899)

  Get the USB product ID of an opened gamepad, if available.

  **Result:** the USB product ID, or zero if unavailable.

  **Call shape [`SDL_GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L2899):**

  ```lm2
  io\input\sdl\GetGamepadProduct(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the product ID isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadProductForID

  </details>

  **C implementation:** [SDL_gamepad.c:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4076)

  Source: [SDL_gamepad.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-945) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885) · [SDL_gamepad.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-959) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_970fbbedf7a2bd85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadProduct](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProduct) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L1023)

  Get the USB product ID of a gamepad, if available.

  **Result:** the USB product ID of the selected gamepad. If called on an
  invalid index, this function returns zero.

  **Call shape [`SDL_GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L1023):**

  ```lm2
  io\input\sdl\GetGamepadProductForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened. If the product ID isn't
  available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadProduct
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3127)

  Source: [SDL_gamepad.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-648) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_gamepad.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-665) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aeb77d18af120d70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadProductForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2906)

  Get the product version of an opened gamepad, if available.

  **Result:** the USB product version, or zero if unavailable.

  **Call shape [`SDL_GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L2906):**

  ```lm2
  io\input\sdl\GetGamepadProductVersion(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the product version isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadProductVersionForID

  </details>

  **C implementation:** [SDL_gamepad.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4086)

  Source: [SDL_gamepad.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-961) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885) · [SDL_gamepad.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-975) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55583181dbbd01ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1030)

  Get the product version of a gamepad, if available.

  **Result:** the product version of the selected gamepad. If called on an
  invalid index, this function returns zero.

  **Call shape [`SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1030):**

  ```lm2
  io\input\sdl\GetGamepadProductVersionForID(input_instance_id)
  ```

  <a id="worked-capi_0e0c3d330834a544"></a>
  **LMX example · `SDL_GetGamepadProductVersionForID`**

  Collect the inputs of `GetGamepadProductVersionForID` in one method description.

  ```lm2
  ReadGetGamepadProductVersionForID:
      instance_id :io\input\sdl\SDL_JoystickID
      return: io\input\sdl\Uint16
      run:
          return: io\input\sdl\GetGamepadProductVersionForID(instance_id)
  ```

  Calling `run` yields a `Uint16` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened. If the product version
  isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadProductVersion
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3132)

  Source: [SDL_gamepad.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-667) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_gamepad.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-684) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0e0c3d330834a544).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProductVersionForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2881)

  Get the properties associated with an opened gamepad.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L2881):**

  ```lm2
  io\input\sdl\GetGamepadProperties(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These properties are shared with the underlying joystick object.

  The following read-only properties are provided by SDL:

  - `SDL_PROP_GAMEPAD_CAP_MONO_LED_BOOLEAN`: true if this gamepad has an LED
  that has adjustable brightness
  - `SDL_PROP_GAMEPAD_CAP_RGB_LED_BOOLEAN`: true if this gamepad has an LED
  that has adjustable color
  - `SDL_PROP_GAMEPAD_CAP_PLAYER_LED_BOOLEAN`: true if this gamepad has a
  player LED
  - `SDL_PROP_GAMEPAD_CAP_RUMBLE_BOOLEAN`: true if this gamepad has
  left/right rumble
  - `SDL_PROP_GAMEPAD_CAP_TRIGGER_RUMBLE_BOOLEAN`: true if this gamepad has
  simple trigger rumble

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3966)

  Source: [SDL_gamepad.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-785) · [LMX adapter: io.lm2:2874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2874) · [SDL_gamepad.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-812) · [LMX adapter: io.lm2:2874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9146e86fd1084567).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadProperties](https://wiki.libsdl.org/SDL3/SDL_GetGamepadProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L2951)

  Get the serial number of an opened gamepad, if available.

  **Result:** the serial number, or NULL if unavailable.

  **Call shape [`SDL_GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L2951):**

  ```lm2
  io\input\sdl\GetGamepadSerial(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the serial number of the gamepad, or NULL if it is not available.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4106)

  Source: [SDL_gamepad.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-991) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928) · [SDL_gamepad.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1003) · [LMX adapter: io.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_936ce95f1cae951d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadSerial](https://wiki.libsdl.org/SDL3/SDL_GetGamepadSerial) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L930)

  Convert from an SDL_GamepadType enum to a string.

  **Result:** a string for the given type, or NULL if an invalid type is
  specified. The string returned is of the format used by
  SDL_Gamepad mapping strings.

  **Call shape [`SDL_GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L930):**

  ```lm2
  io\input\sdl\GetGamepadStringForType(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert an enum to its string equivalent

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadTypeFromString

  </details>

  **C implementation:** [SDL_gamepad.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1525)

  Source: [SDL_gamepad.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1522) · [SDL_gamepad.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1174) · [LMX adapter: io.lm2:922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_db1c4cdf04365c9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadStringForType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadStringForType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2839)

  Get the type of an opened gamepad.

  **Result:** the gamepad type, or SDL_GAMEPAD_TYPE_UNKNOWN if it's not
  available.

  **Call shape [`SDL_GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2839):**

  ```lm2
  io\input\sdl\GetGamepadType(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadTypeForID

  </details>

  **C implementation:** [SDL_gamepad.c:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4011)

  Source: [SDL_gamepad.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-866) · [LMX adapter: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2832) · [SDL_gamepad.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-879) · [LMX adapter: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f36e161bed262fad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetGamepadType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L993)

  Get the type of a gamepad.

  **Result:** the gamepad type.

  **Call shape [`SDL_GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L993):**

  ```lm2
  io\input\sdl\GetGamepadTypeForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadType
  sa: SDL_GetGamepads
  sa: SDL_GetRealGamepadTypeForID

  </details>

  **C implementation:** [SDL_gamepad.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3137)

  Source: [SDL_gamepad.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-686) · [LMX adapter: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-986) · [SDL_gamepad.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-702) · [LMX adapter: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ee764e1d8c2b7f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1431)

  Convert a string into SDL_GamepadType enum.

  **Result:** the SDL_GamepadType enum corresponding to the input string, or
  `SDL_GAMEPAD_TYPE_UNKNOWN` if no match was found.

  **Call shape [`SDL_GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L1431):**

  ```lm2
  io\input\sdl\GetGamepadTypeFromString(input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is called internally to translate SDL_Gamepad mapping strings
  for the underlying joystick device into the consistent SDL_Gamepad mapping.
  You do not normally need to call this function unless you are parsing
  SDL_Gamepad mappings in your own code.

  convert a string to its enum equivalent

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadStringForType

  </details>

  **C implementation:** [SDL_gamepad.c:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1502)

  Source: [SDL_gamepad.c:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-1499) · [SDL_gamepad.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1154) · [LMX adapter: io.lm2:1423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1423)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f4ca1aa973d80ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadTypeFromString](https://wiki.libsdl.org/SDL3/SDL_GetGamepadTypeFromString) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2913)

  Get the USB vendor ID of an opened gamepad, if available.

  **Result:** the USB vendor ID, or zero if unavailable.

  **Call shape [`SDL_GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L2913):**

  ```lm2
  io\input\sdl\GetGamepadVendor(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the vendor ID isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadVendorForID

  </details>

  **C implementation:** [SDL_gamepad.c:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4066)

  Source: [SDL_gamepad.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-929) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885) · [SDL_gamepad.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-943) · [LMX adapter: io.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e054f6aefa8c70eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadVendor](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1037)

  Get the USB vendor ID of a gamepad, if available.

  **Result:** the USB vendor ID of the selected gamepad. If called on an invalid
  index, this function returns zero.

  **Call shape [`SDL_GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1037):**

  ```lm2
  io\input\sdl\GetGamepadVendorForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened. If the vendor ID isn't
  available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadVendor
  sa: SDL_GetGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3122)

  Source: [SDL_gamepad.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-629) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_gamepad.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-646) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cd38e97f01577cad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGamepadVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetGamepadVendorForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3202)

  Get the firmware version of an opened joystick, if available.

  **Result:** the firmware version of the selected joystick, or 0 if
  unavailable.

  **Call shape [`SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L3202):**

  ```lm2
  io\input\sdl\GetJoystickFirmwareVersion(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the firmware version isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3638)

  Source: [SDL_joystick.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-909) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195) · [SDL_joystick.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-922) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7ed7afb14ca56aea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickFirmwareVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFirmwareVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L1172)

  Get the SDL_Joystick associated with an instance ID, if it has been opened.

  **Result:** an SDL_Joystick on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L1172):**

  ```lm2
  io\input\sdl\GetJoystickFromID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the SDL_Joystick associated with an instance id.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1908)

  Source: [SDL_joystick.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1905) · [SDL_joystick.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-397) · [LMX adapter: io.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0919ad7206e2ddb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickFromID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1479)

  Get the SDL_Joystick associated with a player index.

  **Result:** an SDL_Joystick on success or NULL on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1479):**

  ```lm2
  io\input\sdl\GetJoystickFromPlayerIndex(input_player_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the SDL_Joystick associated with a player index.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex
  sa: SDL_SetJoystickPlayerIndex

  </details>

  **C implementation:** [SDL_joystick.c:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1925)

  Source: [SDL_joystick.c:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1922) · [SDL_joystick.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-410) · [LMX adapter: io.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67e8863861195a1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickFromPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickFromPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3145)

  Get the implementation-dependent GUID for the joystick.

  **Result:** the GUID of the given joystick. If called on an invalid index,
  this function returns a zero GUID; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L3145):**

  ```lm2
  io\input\sdl\GetJoystickGUID(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function requires an open joystick.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID
  sa: SDL_GUIDToString

  </details>

  **C implementation:** [SDL_joystick.c:3566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3566)

  Source: [SDL_joystick.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-842) · [LMX adapter: io.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3137) · [SDL_joystick.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-859) · [LMX adapter: io.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3137)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88b29367da767372).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickGUID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L982)

  Get the implementation-dependent GUID of a joystick.

  **Result:** the GUID of the selected joystick. If called with an invalid
  instance_id, this function returns a zero GUID.

  **Call shape [`SDL_GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L982):**

  ```lm2
  io\input\sdl\GetJoystickGUIDForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened.

  return the guid for this index

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickGUID
  sa: SDL_GUIDToString

  </details>

  **C implementation:** [SDL_joystick.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3488)

  Source: [SDL_joystick.c:3487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3487) · [SDL_joystick.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-285) · [LMX adapter: io.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-967)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36809819eab90aea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickGUIDForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1535)

  Get the device information encoded in a SDL_GUID structure.

  **Call shape [`SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L1535):**

  ```lm2
  io\input\sdl\GetJoystickGUIDInfo(input_guid input_vendor input_product input_version input_crc16)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickGUIDForID

  </details>

  **C implementation:** [SDL_joystick.c:2860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2860)

  Source: [SDL_joystick.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-953) · [LMX adapter: io.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1524) · [SDL_joystick.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-972) · [LMX adapter: io.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1524)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ad3fd57330e52007).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickGUIDInfo](https://wiki.libsdl.org/SDL3/SDL_GetJoystickGUIDInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3169)

  Get the instance ID of an opened joystick.

  **Result:** the instance ID of the specified joystick on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L3169):**

  ```lm2
  io\input\sdl\GetJoystickID(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the instance id for this opened joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1890)

  Source: [SDL_joystick.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1887) · [SDL_joystick.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-987) · [LMX adapter: io.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2daaea183ea944ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3235)

  Get the implementation dependent name of a joystick.

  **Result:** the name of the selected joystick. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L3235):**

  ```lm2
  io\input\sdl\GetJoystickName(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the friendly name of this joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickNameForID

  </details>

  **C implementation:** [SDL_joystick.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1965)

  Source: [SDL_joystick.c:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1962) · [SDL_joystick.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-778) · [LMX adapter: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9719d5a4182d669).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickName](https://wiki.libsdl.org/SDL3/SDL_GetJoystickName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L1089)

  Get the implementation dependent name of a joystick.

  **Result:** the name of the selected joystick. If no name can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L1089):**

  ```lm2
  io\input\sdl\GetJoystickNameForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickName
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1040)

  Source: [SDL_joystick.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-232) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065) · [SDL_joystick.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-248) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9e20500eb80cdd01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickNameForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3243)

  Get the implementation dependent path of a joystick.

  **Result:** the path of the selected joystick. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L3243):**

  ```lm2
  io\input\sdl\GetJoystickPath(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the implementation dependent path of this joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickPathForID

  </details>

  **C implementation:** [SDL_joystick.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1989)

  Source: [SDL_joystick.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1986) · [SDL_joystick.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-793) · [LMX adapter: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f9ebbf63a0f1c75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickPath](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L1097)

  Get the implementation dependent path of a joystick.

  **Result:** the path of the selected joystick. If no path can be found, this
  function returns NULL; call SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L1097):**

  ```lm2
  io\input\sdl\GetJoystickPathForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened.

  Get the implementation dependent path of a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickPath
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1054)

  Source: [SDL_joystick.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1051) · [SDL_joystick.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-250) · [LMX adapter: io.lm2:1065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_16340c53e5703ec5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickPathForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPathForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3261)

  Get the player index of an opened joystick.

  **Result:** the player index, or -1 if it's not available.

  **Call shape [`SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L3261):**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndex(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For XInput controllers this returns the XInput user index. Many joysticks
  will not be able to supply this information.

  Get the player index of an opened joystick, or -1 if it's not available

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetJoystickPlayerIndex

  </details>

  **C implementation:** [SDL_joystick.c:2012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2012)

  Source: [SDL_joystick.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2009) · [SDL_joystick.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-808) · [LMX adapter: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fe8da8cc9ea6ad4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1115)

  Get the player index of a joystick.

  **Result:** the player index of a joystick, or -1 if it's not available.

  **Call shape [`SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1115):**

  ```lm2
  io\input\sdl\GetJoystickPlayerIndexForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened.

  Get the player index of a joystick, or -1 if it's not available

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1075)

  Source: [SDL_joystick.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1072) · [SDL_joystick.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-268) · [LMX adapter: io.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_212293911eb1dec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickPlayerIndexForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickPlayerIndexForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3209)

  Get the USB product ID of an opened joystick, if available.

  **Result:** the USB product ID of the selected joystick, or 0 if unavailable.

  **Call shape [`SDL_GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L3209):**

  ```lm2
  io\input\sdl\GetJoystickProduct(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the product ID isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickProductForID

  </details>

  **C implementation:** [SDL_joystick.c:3606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3606)

  Source: [SDL_joystick.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-877) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195) · [SDL_joystick.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-891) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f122b33d8f32e12d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickProduct](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProduct) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L1045)

  Get the USB product ID of a joystick, if available.

  **Result:** the USB product ID of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Call shape [`SDL_GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L1045):**

  ```lm2
  io\input\sdl\GetJoystickProductForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened. If the product ID isn't
  available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickProduct
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:3524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3524)

  Source: [SDL_joystick.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-322) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_joystick.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-339) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_29982f6cafcfc69d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickProductForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3216)

  Get the product version of an opened joystick, if available.

  **Result:** the product version of the selected joystick, or 0 if unavailable.

  **Call shape [`SDL_GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L3216):**

  ```lm2
  io\input\sdl\GetJoystickProductVersion(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the product version isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickProductVersionForID

  </details>

  **C implementation:** [SDL_joystick.c:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3629)

  Source: [SDL_joystick.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-893) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195) · [SDL_joystick.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-907) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_91de7357981f4899).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickProductVersion](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersion) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1053)

  Get the product version of a joystick, if available.

  **Result:** the product version of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Call shape [`SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1053):**

  ```lm2
  io\input\sdl\GetJoystickProductVersionForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened. If the product version
  isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickProductVersion
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3543)

  Source: [SDL_joystick.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-341) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_joystick.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-358) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2876610c4ca4894e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickProductVersionForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProductVersionForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3191)

  Get the properties associated with a joystick.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L3191):**

  ```lm2
  io\input\sdl\GetJoystickProperties(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_JOYSTICK_CAP_MONO_LED_BOOLEAN`: true if this joystick has an
  LED that has adjustable brightness
  - `SDL_PROP_JOYSTICK_CAP_RGB_LED_BOOLEAN`: true if this joystick has an LED
  that has adjustable color
  - `SDL_PROP_JOYSTICK_CAP_PLAYER_LED_BOOLEAN`: true if this joystick has a
  player LED
  - `SDL_PROP_JOYSTICK_CAP_RUMBLE_BOOLEAN`: true if this joystick has
  left/right rumble
  - `SDL_PROP_JOYSTICK_CAP_TRIGGER_RUMBLE_BOOLEAN`: true if this joystick has
  simple trigger rumble

  Get the properties associated with a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1944)

  Source: [SDL_joystick.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1941) · [SDL_joystick.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-746) · [LMX adapter: io.lm2:3184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5dc73301a26505d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickProperties](https://wiki.libsdl.org/SDL3/SDL_GetJoystickProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3250)

  Get the serial number of an opened joystick, if available.

  **Result:** the serial number of the selected joystick, or NULL if
  unavailable.

  **Call shape [`SDL_GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L3250):**

  ```lm2
  io\input\sdl\GetJoystickSerial(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns the serial number of the joystick, or NULL if it is not available.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:3653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3653)

  Source: [SDL_joystick.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-924) · [LMX adapter: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3227) · [SDL_joystick.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-937) · [LMX adapter: io.lm2:3227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3227)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_03a0efe22766d595).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickSerial](https://wiki.libsdl.org/SDL3/SDL_GetJoystickSerial) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3180)

  Get the type of an opened joystick.

  **Result:** the SDL_JoystickType of the selected joystick.

  **Call shape [`SDL_GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L3180):**

  ```lm2
  io\input\sdl\GetJoystickType(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickTypeForID

  </details>

  **C implementation:** [SDL_joystick.c:3668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3668)

  Source: [SDL_joystick.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-939) · [LMX adapter: io.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3173) · [SDL_joystick.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-951) · [LMX adapter: io.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fecb2efbedfa4200).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickType](https://wiki.libsdl.org/SDL3/SDL_GetJoystickType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1012)

  Get the type of a joystick, if available.

  **Result:** the SDL_JoystickType of the selected joystick. If called with an
  invalid instance_id, this function returns
  `SDL_JOYSTICK_TYPE_UNKNOWN`.

  **Call shape [`SDL_GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1012):**

  ```lm2
  io\input\sdl\GetJoystickTypeForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickType
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3552)

  Source: [SDL_joystick.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-360) · [LMX adapter: io.lm2:1004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1004) · [SDL_joystick.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-377) · [LMX adapter: io.lm2:1004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1004)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e4220d07413e7df9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickTypeForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3223)

  Get the USB vendor ID of an opened joystick, if available.

  **Result:** the USB vendor ID of the selected joystick, or 0 if unavailable.

  **Call shape [`SDL_GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L3223):**

  ```lm2
  io\input\sdl\GetJoystickVendor(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the vendor ID isn't available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickVendorForID

  </details>

  **C implementation:** [SDL_joystick.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3583)

  Source: [SDL_joystick.h:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-861) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195) · [SDL_joystick.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-875) · [LMX adapter: io.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a852fb263630303b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickVendor](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendor) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1061)

  Get the USB vendor ID of a joystick, if available.

  **Result:** the USB vendor ID of the selected joystick. If called with an
  invalid instance_id, this function returns 0.

  **Call shape [`SDL_GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1061):**

  ```lm2
  io\input\sdl\GetJoystickVendorForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any joysticks are opened. If the vendor ID isn't
  available this function returns 0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickVendor
  sa: SDL_GetJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-3505)

  Source: [SDL_joystick.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-303) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016) · [SDL_joystick.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-320) · [LMX adapter: io.lm2:1016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b761b66e8ffee13).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetJoystickVendorForID](https://wiki.libsdl.org/SDL3/SDL_GetJoystickVendorForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3269)

  Get the number of general axis controls on a joystick.

  **Result:** the number of axis controls/number of axes on success or -1 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L3269):**

  ```lm2
  io\input\sdl\GetNumJoystickAxes(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Often, the directional pad on a game controller will either look like 4
  separate buttons or a POV hat, and not axes, but all of this is up to the
  device and platform.

  Get the number of multi-dimensional axis controls on a joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickAxis
  sa: SDL_GetNumJoystickBalls
  sa: SDL_GetNumJoystickButtons
  sa: SDL_GetNumJoystickHats

  </details>

  **C implementation:** [SDL_joystick.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1675)

  Source: [SDL_joystick.c:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1672) · [SDL_joystick.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1000) · [LMX adapter: io.lm2:3254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5938cd522dc608fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumJoystickAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumJoystickAxes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2846)

  Get the type of an opened gamepad, ignoring any mapping override.

  **Result:** the gamepad type, or SDL_GAMEPAD_TYPE_UNKNOWN if it's not
  available.

  **Call shape [`SDL_GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L2846):**

  ```lm2
  io\input\sdl\GetRealGamepadType(input_gamepad)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRealGamepadTypeForID

  </details>

  **C implementation:** [SDL_gamepad.c:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4032)

  Source: [SDL_gamepad.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-881) · [LMX adapter: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2832) · [SDL_gamepad.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-894) · [LMX adapter: io.lm2:2832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f0edb0043a8111fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRealGamepadType](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1000)

  Get the type of a gamepad, ignoring any mapping override.

  **Result:** the gamepad type.

  **Call shape [`SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1000):**

  ```lm2
  io\input\sdl\GetRealGamepadTypeForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any gamepads are opened.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadTypeForID
  sa: SDL_GetGamepads
  sa: SDL_GetRealGamepadType

  </details>

  **C implementation:** [SDL_gamepad.c:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3167)

  Source: [SDL_gamepad.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-704) · [LMX adapter: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-986) · [SDL_gamepad.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-720) · [LMX adapter: io.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-986)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_94ed8509d0675649).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetRealGamepadTypeForID](https://wiki.libsdl.org/SDL3/SDL_GetRealGamepadTypeForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1953)

  Set the player index of an opened gamepad.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1953):**

  ```lm2
  io\input\sdl\SetGamepadPlayerIndex(input_gamepad input_player_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the player index of an opened gamepad

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetGamepadPlayerIndex

  </details>

  **C implementation:** [SDL_gamepad.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4055)

  Source: [SDL_gamepad.c:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4052) · [SDL_gamepad.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-912) · [LMX adapter: io.lm2:1943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1943)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3780d3a1e7ef9100).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetGamepadPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_SetGamepadPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2308)

  Set the player index of an opened joystick.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L2308):**

  ```lm2
  io\input\sdl\SetJoystickPlayerIndex(input_joystick input_player_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the player index of an opened joystick

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetJoystickPlayerIndex

  </details>

  **C implementation:** [SDL_joystick.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2030)

  Source: [SDL_joystick.c:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2027) · [SDL_joystick.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-825) · [LMX adapter: io.lm2:2298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_600927a9c87561df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickPlayerIndex](https://wiki.libsdl.org/SDL3/SDL_SetJoystickPlayerIndex) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

| Arguments | Purpose and use |
| --- | --- |
| `joystick`, `gamepad` | The open device receiving effects or an LED color. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | The respective motor strengths use Uint16 values from 0 to 65535; duration is milliseconds. Zero strengths stop rumble. |
| `data`, `size` | Send*Effect reads an effect description from the size-byte input buffer; its format is device-specific. |
| `red`, `green`, `blue` | Input LED components from 0 to 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3301)

  Query if a joystick has haptic features.

  **Result:** true if the joystick is haptic or false if it isn't.

  **Call shape [`SDL_IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L3301):**

  ```lm2
  io\input\sdl\IsJoystickHaptic(input_joystick)
  ```

  <a id="worked-capi_38c0711c98c8cdf9"></a>
  **LMX example · `SDL_IsJoystickHaptic`**

  Record the answer from `IsJoystickHaptic` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\IsJoystickHaptic(joystick)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenHapticFromJoystick

  </details>

  **C implementation:** [SDL_haptic.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-303)

  Source: [SDL_haptic.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1080) · [LMX adapter: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3294) · [SDL_haptic.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1090) · [LMX adapter: io.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38c0711c98c8cdf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_IsJoystickHaptic](https://wiki.libsdl.org/SDL3/SDL_IsJoystickHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3321)

  Open a haptic device for use from a joystick device.

  **Result:** a valid haptic device identifier on success or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L3321):**

  ```lm2
  io\input\sdl\OpenHapticFromJoystick(input_joystick)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must still close the haptic device separately. It will not be closed
  with the joystick.

  When opened from a joystick you should first close the haptic device before
  closing the joystick device. If not, on some implementations the haptic
  device will also get unallocated and you'll be unable to use force feedback
  on that device.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseHaptic
  sa: SDL_IsJoystickHaptic

  </details>

  **C implementation:** [SDL_haptic.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-324)

  Source: [SDL_haptic.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1092) · [LMX adapter: io.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3313) · [SDL_haptic.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1112) · [LMX adapter: io.lm2:3313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9bb58242c8fe1733).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenHapticFromJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenHapticFromJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1906)

  Start a rumble effect on a gamepad.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1906):**

  ```lm2
  io\input\sdl\RumbleGamepad(input_gamepad input_low_frequency_rumble input_high_frequency_rumble input_duration_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each call to this function cancels any previous rumble effect, and calling
  it with 0 intensity stops any rumbling.

  This function requires you to process SDL events or call
  SDL_UpdateJoysticks() to update rumble state.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4263)

  Source: [SDL_gamepad.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1514) · [LMX adapter: io.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1894) · [SDL_gamepad.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1536) · [LMX adapter: io.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1894)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_133c339339da6643).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RumbleGamepad](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1890)

  Start a rumble effect in the gamepad's triggers.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1890):**

  ```lm2
  io\input\sdl\RumbleGamepadTriggers(input_gamepad input_left_rumble input_right_rumble input_duration_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each call to this function cancels any previous trigger rumble effect, and
  calling it with 0 intensity stops any rumbling.

  Note that this is rumbling of the _triggers_ and not the gamepad as a
  whole. This is currently only supported on Xbox One gamepads. If you want
  the (more common) whole-gamepad rumble, use SDL_RumbleGamepad() instead.

  This function requires you to process SDL events or call
  SDL_UpdateJoysticks() to update rumble state.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RumbleGamepad

  </details>

  **C implementation:** [SDL_gamepad.c:4273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4273)

  Source: [SDL_gamepad.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1538) · [LMX adapter: io.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1878) · [SDL_gamepad.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1566) · [LMX adapter: io.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff5f82670245eaa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RumbleGamepadTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleGamepadTriggers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2221)

  Start a rumble effect.

  **Result:** true, or false if rumble isn't supported on this joystick.

  **Call shape [`SDL_RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L2221):**

  ```lm2
  io\input\sdl\RumbleJoystick(input_joystick input_low_frequency_rumble input_high_frequency_rumble input_duration_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each call to this function cancels any previous rumble effect, and calling
  it with 0 intensity stops any rumbling.

  This function requires you to process SDL events or call
  SDL_UpdateJoysticks() to update rumble state.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2045)

  Source: [SDL_joystick.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1238) · [LMX adapter: io.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2209) · [SDL_joystick.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1259) · [LMX adapter: io.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2209)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a0975cf82240c5c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RumbleJoystick](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2205)

  Start a rumble effect in the joystick's triggers.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L2205):**

  ```lm2
  io\input\sdl\RumbleJoystickTriggers(input_joystick input_left_rumble input_right_rumble input_duration_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each call to this function cancels any previous trigger rumble effect, and
  calling it with 0 intensity stops any rumbling.

  Note that this is rumbling of the _triggers_ and not the game controller as
  a whole. This is currently only supported on Xbox One controllers. If you
  want the (more common) whole-controller rumble, use SDL_RumbleJoystick()
  instead.

  This function requires you to process SDL events or call
  SDL_UpdateJoysticks() to update rumble state.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RumbleJoystick

  </details>

  **C implementation:** [SDL_joystick.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2089)

  Source: [SDL_joystick.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1261) · [LMX adapter: io.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2193) · [SDL_joystick.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1290) · [LMX adapter: io.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_13974f2aa8917344).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RumbleJoystickTriggers](https://wiki.libsdl.org/SDL3/SDL_RumbleJoystickTriggers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1938)

  Send a gamepad specific effect packet.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1938):**

  ```lm2
  io\input\sdl\SendGamepadEffect(input_gamepad input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4293)

  Source: [SDL_gamepad.h:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1590) · [LMX adapter: io.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1927) · [SDL_gamepad.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1603) · [LMX adapter: io.lm2:1927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1927)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f422bde2c52a61ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SendGamepadEffect](https://wiki.libsdl.org/SDL3/SDL_SendGamepadEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2253)

  Send a joystick specific effect packet.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L2253):**

  ```lm2
  io\input\sdl\SendJoystickEffect(input_joystick input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:2160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2160)

  Source: [SDL_joystick.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1314) · [LMX adapter: io.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2242) · [SDL_joystick.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1327) · [LMX adapter: io.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5c220499288a176).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SendJoystickEffect](https://wiki.libsdl.org/SDL3/SDL_SendJoystickEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1922)

  Update a gamepad's LED color.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1922):**

  ```lm2
  io\input\sdl\SetGamepadLED(input_gamepad input_red input_green input_blue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An example of a joystick LED is the light on the back of a PlayStation 4's
  DualShock 4 controller.

  For gamepads with a single color LED, the maximum of the RGB values will be
  used as the LED brightness.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_gamepad.c:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4283)

  Source: [SDL_gamepad.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1568) · [LMX adapter: io.lm2:1911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1911) · [SDL_gamepad.h:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1588) · [LMX adapter: io.lm2:1911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5bc03635a40680af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetGamepadLED](https://wiki.libsdl.org/SDL3/SDL_SetGamepadLED) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2237)

  Update a joystick's LED color.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L2237):**

  ```lm2
  io\input\sdl\SetJoystickLED(input_joystick input_red input_green input_blue)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An example of a joystick LED is the light on the back of a PlayStation 4's
  DualShock 4 controller.

  For joysticks with a single color LED, the maximum of the RGB values will
  be used as the LED brightness.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_joystick.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2129)

  Source: [SDL_joystick.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1292) · [LMX adapter: io.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2226) · [SDL_joystick.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1312) · [LMX adapter: io.lm2:2226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81e79a5898f90c5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickLED](https://wiki.libsdl.org/SDL3/SDL_SetJoystickLED) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Instance_id is the device SDL_JoystickID; Open returns an open gamepad or joystick for subsequent operations.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L1160)

  Open a gamepad for use.

  **Result:** a gamepad identifier or NULL if an error occurred; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L1160):**

  ```lm2
  io\input\sdl\OpenGamepad(input_instance_id)
  ```

  <a id="worked-capi_af464113b3c0a0a6"></a>
  **LMX example · `SDL_OpenGamepad`**

  Save the address returned by `OpenGamepad` and check it before accessing the data.

  ```lm2
  address :@io\input\sdl\SDL_Gamepad io\input\sdl\OpenGamepad(instance_id)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Open a gamepad for use

  This function returns a gamepad identifier, or NULL if an error occurred.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseGamepad
  sa: SDL_IsGamepad

  </details>

  **C implementation:** [SDL_gamepad.c:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3326)

  Source: [SDL_gamepad.c:3321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-3321) · [SDL_gamepad.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-740) · [LMX adapter: io.lm2:1145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_af464113b3c0a0a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenGamepad](https://wiki.libsdl.org/SDL3/SDL_OpenGamepad) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L1179)

  Open a joystick for use.

  **Result:** a joystick identifier or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L1179):**

  ```lm2
  io\input\sdl\OpenJoystick(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The joystick subsystem must be initialized before a joystick can be opened
  for use.

  Open a joystick for use - the index passed as an argument refers to
  the N'th joystick on the system.  This index is the value which will
  identify this joystick in future joystick events.

  This function returns a joystick identifier, or NULL if an error occurred.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseJoystick

  </details>

  **C implementation:** [SDL_joystick.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1330)

  Source: [SDL_joystick.c:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-1323) · [SDL_joystick.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-379) · [LMX adapter: io.lm2:1164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3aea13bbcf7d101f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Game controller](https://en.wikipedia.org/wiki/Game_controller) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenJoystick](https://wiki.libsdl.org/SDL3/SDL_OpenJoystick) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Enabled switches gamepad or joystick events on or off.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2592)

  Set the state of gamepad event processing.

  **Call shape [`SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2592):**

  ```lm2
  io\input\sdl\SetGamepadEventsEnabled(input_enabled)
  ```

  <a id="worked-capi_0c671e049c82e9ff"></a>
  **LMX example · `SDL_SetGamepadEventsEnabled`**

  Call `SetGamepadEventsEnabled` only after a settings change.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetGamepadEventsEnabled(enabled)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  If gamepad events are disabled, you must call SDL_UpdateGamepads() yourself
  and check the state of the gamepad when you want gamepad information.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GamepadEventsEnabled
  sa: SDL_UpdateGamepads

  </details>

  **C implementation:** [SDL_gamepad.c:4476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_gamepad.c&lang=en#line-4476)

  Source: [SDL_gamepad.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1092) · [LMX adapter: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2587) · [SDL_gamepad.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gamepad.h&lang=en#line-1107) · [LMX adapter: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0c671e049c82e9ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetGamepadEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_SetGamepadEventsEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2598)

  Set the state of joystick event processing.

  **Call shape [`SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L2598):**

  ```lm2
  io\input\sdl\SetJoystickEventsEnabled(input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If joystick events are disabled, you must call SDL_UpdateJoysticks()
  yourself and check the state of the joystick when you want joystick
  information.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_JoystickEventsEnabled
  sa: SDL_UpdateJoysticks

  </details>

  **C implementation:** [SDL_joystick.c:2837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fjoystick%2FSDL_joystick.c&lang=en#line-2837)

  Source: [SDL_joystick.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1081) · [LMX adapter: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2587) · [SDL_joystick.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_joystick.h&lang=en#line-1097) · [LMX adapter: io.lm2:2587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_28a219371b774ad7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetJoystickEventsEnabled](https://wiki.libsdl.org/SDL3/SDL_SetJoystickEventsEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-touch"></a>
## Touch and pen input

A touch contact or pen has an identifier and coordinates; additional properties depend on the device.

| Arguments | Purpose and use |
| --- | --- |
| `instance_id` | An SDL_PenID for a pen-kind query or an SDL_HapticID for opening a haptic device. |
| `touchID` | The touch device whose name, type or current contacts are queried. |
| `count` | The output number of devices or fingers in the returned array. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1250)

  Get the device type of the given pen.

  **Result:** the device type of the given pen, or SDL_PEN_DEVICE_TYPE_INVALID
  on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1250):**

  ```lm2
  io\input\sdl\GetPenDeviceType(input_instance_id)
  ```

  <a id="worked-capi_f884441ba237fe30"></a>
  **LMX example · `SDL_GetPenDeviceType`**

  Collect the inputs of `GetPenDeviceType` in one method description.

  ```lm2
  ReadGetPenDeviceType:
      instance_id :io\input\sdl\SDL_PenID
      return: io\input\sdl\SDL_PenDeviceType
      run:
          return: io\input\sdl\GetPenDeviceType(instance_id)
  ```

  Calling `run` yields a `SDL_PenDeviceType` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Many platforms do not supply this information, so an app must always be
  prepared to get an SDL_PEN_DEVICE_TYPE_UNKNOWN result.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_pen.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_pen.c&lang=en#line-231)

  Source: [SDL_pen.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pen.h&lang=en#line-175) · [LMX adapter: io.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1242) · [SDL_pen.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_pen.h&lang=en#line-189) · [LMX adapter: io.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1242)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f884441ba237fe30).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPenDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetPenDeviceType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1298)

  Get the touch device name as reported from the driver.

  **Result:** touch device name, or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1298):**

  ```lm2
  io\input\sdl\GetTouchDeviceName(input_touchID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_touch.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=en#line-148)

  Source: [SDL_touch.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-142) · [LMX adapter: io.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1291) · [SDL_touch.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-151) · [LMX adapter: io.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1291)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c1a71271f71b8bf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Touchscreen](https://en.wikipedia.org/wiki/Touchscreen) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTouchDeviceName](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1287)

  Get the type of the given touch device.

  **Result:** touch device type.

  **Call shape [`SDL_GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1287):**

  ```lm2
  io\input\sdl\GetTouchDeviceType(input_touchID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_touch.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=en#line-164)

  Source: [SDL_touch.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-153) · [LMX adapter: io.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1280) · [SDL_touch.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-161) · [LMX adapter: io.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_78c6b92fdee32699).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Touchscreen](https://en.wikipedia.org/wiki/Touchscreen) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTouchDeviceType](https://wiki.libsdl.org/SDL3/SDL_GetTouchDeviceType) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3503)

  Get a list of registered touch devices.

  **Result:** a 0 terminated array of touch device IDs or NULL on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L3503):**

  ```lm2
  io\input\sdl\GetTouchDevices(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On some platforms SDL first sees the touch device if it was actually used.
  Therefore the returned list might be empty, although devices are available.
  After using all devices at least once the number will be correct.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_touch.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=en#line-86)

  Source: [SDL_touch.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-125) · [LMX adapter: io.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3495) · [SDL_touch.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-140) · [LMX adapter: io.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3495)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_511c2baf8f868b93).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Touchscreen](https://en.wikipedia.org/wiki/Touchscreen) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTouchDevices](https://wiki.libsdl.org/SDL3/SDL_GetTouchDevices) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1639)

  Get a list of active fingers for a given touch device.

  **Result:** a NULL terminated array of SDL_Finger pointers or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L1639):**

  ```lm2
  io\input\sdl\GetTouchFingers(input_touchID input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_touch.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_touch.c&lang=en#line-204)

  Source: [SDL_touch.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-163) · [LMX adapter: io.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1629) · [SDL_touch.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_touch.h&lang=en#line-176) · [LMX adapter: io.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dea12a31209940d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Touchscreen](https://en.wikipedia.org/wiki/Touchscreen) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetTouchFingers](https://wiki.libsdl.org/SDL3/SDL_GetTouchFingers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L962)

  Open a haptic device for use.

  **Result:** the device identifier or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L962):**

  ```lm2
  io\input\sdl\OpenHaptic(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The index passed as an argument refers to the N'th haptic device on this
  system.

  When opening a haptic device, its gain will be set to maximum and
  autocenter will be disabled. To modify these values use SDL_SetHapticGain()
  and SDL_SetHapticAutocenter().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseHaptic
  sa: SDL_GetHaptics
  sa: SDL_OpenHapticFromJoystick
  sa: SDL_OpenHapticFromMouse
  sa: SDL_SetHapticAutocenter
  sa: SDL_SetHapticGain

  </details>

  **C implementation:** [SDL_haptic.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-190)

  Source: [SDL_haptic.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-994) · [LMX adapter: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-947) · [SDL_haptic.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1017) · [LMX adapter: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_24091b89c578805d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenHaptic](https://wiki.libsdl.org/SDL3/SDL_OpenHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3132)

  Close a haptic device previously opened with SDL_OpenHaptic().

  **Call shape [`SDL_CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3132):**

  ```lm2
  io\input\sdl\CloseHaptic(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **C implementation:** [SDL_haptic.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-419)

  Source: [SDL_haptic.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1114) · [LMX adapter: io.lm2:3127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3127) · [SDL_haptic.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1123) · [LMX adapter: io.lm2:3127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_285392b2b96301fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseHaptic](https://wiki.libsdl.org/SDL3/SDL_CloseHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2141)

  Create a new haptic effect on a specified device.

  **Result:** the ID of the effect on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2141):**

  ```lm2
  io\input\sdl\CreateHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyHapticEffect
  sa: SDL_RunHapticEffect
  sa: SDL_UpdateHapticEffect

  </details>

  **C implementation:** [SDL_haptic.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-525)

  Source: [SDL_haptic.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1201) · [LMX adapter: io.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2131) · [SDL_haptic.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1216) · [LMX adapter: io.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a75d9d2771bfaf47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateHapticEffect](https://wiki.libsdl.org/SDL3/SDL_CreateHapticEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2051)

  Destroy a haptic effect on the device.

  **Call shape [`SDL_DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2051):**

  ```lm2
  io\input\sdl\DestroyHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will stop the effect if it's running. Effects are automatically
  destroyed when the device is closed.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateHapticEffect

  </details>

  **C implementation:** [SDL_haptic.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-653)

  Source: [SDL_haptic.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1279) · [LMX adapter: io.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2044) · [SDL_haptic.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1292) · [LMX adapter: io.lm2:2044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2044)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67711fe8d7e2826f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyHapticEffect](https://wiki.libsdl.org/SDL3/SDL_DestroyHapticEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2032)

  Get the status of the current effect on the specified haptic device.

  **Result:** true if it is playing, false if it isn't playing or haptic status
  isn't supported.

  **Call shape [`SDL_GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L2032):**

  ```lm2
  io\input\sdl\GetHapticEffectStatus(input_haptic input_effect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Device must support the SDL_HAPTIC_STATUS feature.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-676)

  Source: [SDL_haptic.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1294) · [LMX adapter: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2023) · [SDL_haptic.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1308) · [LMX adapter: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2023)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7d2ea2a93ab7a06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticEffectStatus](https://wiki.libsdl.org/SDL3/SDL_GetHapticEffectStatus) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3038)

  Get the haptic device's supported features in bitwise manner.

  **Result:** a list of supported haptic features in bitwise manner (OR'd), or 0
  on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L3038):**

  ```lm2
  io\input\sdl\GetHapticFeatures(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_HapticEffectSupported
  sa: SDL_GetMaxHapticEffects

  </details>

  **C implementation:** [SDL_haptic.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-497)

  Source: [SDL_haptic.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1159) · [LMX adapter: io.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3030) · [SDL_haptic.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1171) · [LMX adapter: io.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3030)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0ab5db84d8b5c7da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticFeatures](https://wiki.libsdl.org/SDL3/SDL_GetHapticFeatures) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L955)

  Get the SDL_Haptic associated with an instance ID, if it has been opened.

  **Result:** an SDL_Haptic on success or NULL on failure or if it hasn't been
  opened yet; call SDL_GetError() for more information.

  **Call shape [`SDL_GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L955):**

  ```lm2
  io\input\sdl\GetHapticFromID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_haptic.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-255)

  Source: [SDL_haptic.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1020) · [LMX adapter: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-947) · [SDL_haptic.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1029) · [LMX adapter: io.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-947)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_48c2248d54691fbb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticFromID](https://wiki.libsdl.org/SDL3/SDL_GetHapticFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3026)

  Get the instance ID of an opened haptic device.

  **Result:** the instance ID of the specified haptic device on success or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L3026):**

  ```lm2
  io\input\sdl\GetHapticID(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_haptic.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-267)

  Source: [SDL_haptic.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1031) · [LMX adapter: io.lm2:3018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3018) · [SDL_haptic.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1040) · [LMX adapter: io.lm2:3018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3018)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_64c10fdf0df8a7d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticID](https://wiki.libsdl.org/SDL3/SDL_GetHapticID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3050)

  Get the implementation dependent name of a haptic device.

  **Result:** the name of the selected haptic device. If no name can be found,
  this function returns NULL; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L3050):**

  ```lm2
  io\input\sdl\GetHapticName(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticNameForID

  </details>

  **C implementation:** [SDL_haptic.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-274)

  Source: [SDL_haptic.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1042) · [LMX adapter: io.lm2:3042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3042) · [SDL_haptic.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1054) · [LMX adapter: io.lm2:3042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3042)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65b5745b1b38b5cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticName](https://wiki.libsdl.org/SDL3/SDL_GetHapticName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L943)

  Get the implementation dependent name of a haptic device.

  **Result:** the name of the selected haptic device. If no name can be found,
  this function returns NULL; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L943):**

  ```lm2
  io\input\sdl\GetHapticNameForID(input_instance_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be called before any haptic devices are opened.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticName
  sa: SDL_OpenHaptic

  </details>

  **C implementation:** [SDL_haptic.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-179)

  Source: [SDL_haptic.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-977) · [LMX adapter: io.lm2:935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-935) · [SDL_haptic.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-992) · [LMX adapter: io.lm2:935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_694784dcc4a04800).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHapticNameForID](https://wiki.libsdl.org/SDL3/SDL_GetHapticNameForID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3447)

  Get a list of currently connected haptic devices.

  **Result:** a 0 terminated array of haptic device instance IDs or NULL on
  failure; call SDL_GetError() for more information. This should be
  freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L3447):**

  ```lm2
  io\input\sdl\GetHaptics(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenHaptic

  </details>

  **C implementation:** [SDL_haptic.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-150)

  Source: [SDL_haptic.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-962) · [LMX adapter: io.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3439) · [SDL_haptic.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-975) · [LMX adapter: io.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9931ee5c750dd881).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetHaptics](https://wiki.libsdl.org/SDL3/SDL_GetHaptics) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3062)

  Get the number of effects a haptic device can store.

  **Result:** the number of effects the haptic device can store or a negative
  error code on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3062):**

  ```lm2
  io\input\sdl\GetMaxHapticEffects(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On some platforms this isn't fully supported, and therefore is an
  approximation. Always check to see if your created effect was actually
  created and do not rely solely on SDL_GetMaxHapticEffects().

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMaxHapticEffectsPlaying
  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-483)

  Source: [SDL_haptic.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1125) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054) · [SDL_haptic.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1141) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0555cbb375441985).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMaxHapticEffects](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffects) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3070)

  Get the number of effects a haptic device can play at the same time.

  **Result:** the number of effects the haptic device can play at the same time
  or -1 on failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L3070):**

  ```lm2
  io\input\sdl\GetMaxHapticEffectsPlaying(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is not supported on all platforms, but will always return a value.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMaxHapticEffects
  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-490)

  Source: [SDL_haptic.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1143) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054) · [SDL_haptic.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1157) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6cb1713200dacae8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMaxHapticEffectsPlaying](https://wiki.libsdl.org/SDL3/SDL_GetMaxHapticEffectsPlaying) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3077)

  Get the number of haptic axes the device has.

  **Result:** the number of axes on success or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L3077):**

  ```lm2
  io\input\sdl\GetNumHapticAxes(input_haptic)
  ```

  <a id="worked-capi_593e02531011d9ea"></a>
  **LMX example · `SDL_GetNumHapticAxes`**

  A directional effect in a plane requires at least two axes. Check the open haptic device.

  ```lm2
  int:
      axes := io\input\sdl\GetNumHapticAxes(device)
      enoughAxes := axes >= 2
      failed := axes < 0
  ```

  A result of 0 or 1 means too few axes. A result of −1 means the query failed and the axis count is unknown.

  <details>
  <summary>Details from the library documentation</summary>

  The number of haptic axes might be useful if working with the
  SDL_HapticDirection effect.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_haptic.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-504)

  Source: [SDL_haptic.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1173) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054) · [SDL_haptic.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1185) · [LMX adapter: io.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_593e02531011d9ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumHapticAxes](https://wiki.libsdl.org/SDL3/SDL_GetNumHapticAxes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2154)

  Check to see if an effect is supported by a haptic device.

  **Result:** true if the effect is supported or false if it isn't.

  **Call shape [`SDL_HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L2154):**

  ```lm2
  io\input\sdl\HapticEffectSupported(input_haptic input_effect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateHapticEffect
  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-511)

  Source: [SDL_haptic.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1187) · [LMX adapter: io.lm2:2145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2145) · [SDL_haptic.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1199) · [LMX adapter: io.lm2:2145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3f23f865b408f231).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HapticEffectSupported](https://wiki.libsdl.org/SDL3/SDL_HapticEffectSupported) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3088)

  Check whether rumble is supported on a haptic device.

  **Result:** true if the effect is supported or false if it isn't.

  **Call shape [`SDL_HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L3088):**

  ```lm2
  io\input\sdl\HapticRumbleSupported(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_InitHapticRumble

  </details>

  **C implementation:** [SDL_haptic.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-809)

  Source: [SDL_haptic.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1399) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1409) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_137e73cd06c206eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HapticRumbleSupported](https://wiki.libsdl.org/SDL3/SDL_HapticRumbleSupported) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3095)

  Initialize a haptic device for simple rumble playback.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3095):**

  ```lm2
  io\input\sdl\InitHapticRumble(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_PlayHapticRumble
  sa: SDL_StopHapticRumble
  sa: SDL_HapticRumbleSupported

  </details>

  **C implementation:** [SDL_haptic.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-817)

  Source: [SDL_haptic.h:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1411) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1424) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_580111508b3dddfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_InitHapticRumble](https://wiki.libsdl.org/SDL3/SDL_InitHapticRumble) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3102)

  Pause a haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L3102):**

  ```lm2
  io\input\sdl\PauseHaptic(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Device must support the `SDL_HAPTIC_PAUSE` feature. Call SDL_ResumeHaptic()
  to resume playback.

  Do not modify the effects nor add new ones while the device is paused. That
  can cause all sorts of weird errors.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResumeHaptic

  </details>

  **C implementation:** [SDL_haptic.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-762)

  Source: [SDL_haptic.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1351) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1368) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea5d0c1d0d6e730).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PauseHaptic](https://wiki.libsdl.org/SDL3/SDL_PauseHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2099)

  Run a simple rumble effect on a haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L2099):**

  ```lm2
  io\input\sdl\PlayHapticRumble(input_haptic input_strength input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_InitHapticRumble
  sa: SDL_StopHapticRumble

  </details>

  **C implementation:** [SDL_haptic.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-853)

  Source: [SDL_haptic.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1426) · [LMX adapter: io.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2088) · [SDL_haptic.h:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1440) · [LMX adapter: io.lm2:2088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2088)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10761a15d4011f6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PlayHapticRumble](https://wiki.libsdl.org/SDL3/SDL_PlayHapticRumble) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3109)

  Resume a haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L3109):**

  ```lm2
  io\input\sdl\ResumeHaptic(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call to unpause after SDL_PauseHaptic().

  since: This function is available since SDL 3.2.0.

  sa: SDL_PauseHaptic

  </details>

  **C implementation:** [SDL_haptic.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-779)

  Source: [SDL_haptic.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1370) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1383) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a751681b640e5578).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ResumeHaptic](https://wiki.libsdl.org/SDL3/SDL_ResumeHaptic) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2067)

  Run the haptic effect on its associated haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2067):**

  ```lm2
  io\input\sdl\RunHapticEffect(input_haptic input_effect input_iterations)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To repeat the effect over and over indefinitely, set `iterations` to
  `SDL_HAPTIC_INFINITY`. (Repeats the envelope - attack and fade.) To make
  one instance of the effect last indefinitely (so the effect does not fade),
  set the effect's `length` in its structure/union to `SDL_HAPTIC_INFINITY`
  instead.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticEffectStatus
  sa: SDL_StopHapticEffect
  sa: SDL_StopHapticEffects

  </details>

  **C implementation:** [SDL_haptic.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-609)

  Source: [SDL_haptic.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1240) · [LMX adapter: io.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2056) · [SDL_haptic.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1262) · [LMX adapter: io.lm2:2056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2056)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8da82d7fdebffd84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RunHapticEffect](https://wiki.libsdl.org/SDL3/SDL_RunHapticEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2113)

  Set the global autocenter of the device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L2113):**

  ```lm2
  io\input\sdl\SetHapticAutocenter(input_haptic input_autocenter)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Autocenter should be between 0 and 100. Setting it to 0 will disable
  autocentering.

  Device must support the SDL_HAPTIC_AUTOCENTER feature.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-741)

  Source: [SDL_haptic.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1332) · [LMX adapter: io.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2104) · [SDL_haptic.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1349) · [LMX adapter: io.lm2:2104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9b7bf5611f1e56ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetHapticAutocenter](https://wiki.libsdl.org/SDL3/SDL_SetHapticAutocenter) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2126)

  Set the global gain of the specified haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L2126):**

  ```lm2
  io\input\sdl\SetHapticGain(input_haptic input_gain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Device must support the SDL_HAPTIC_GAIN feature.

  The user may specify the maximum gain by setting the environment variable
  `SDL_HAPTIC_GAIN_MAX` which should be between 0 and 100. All calls to
  SDL_SetHapticGain() will scale linearly using `SDL_HAPTIC_GAIN_MAX` as the
  maximum.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetHapticFeatures

  </details>

  **C implementation:** [SDL_haptic.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-699)

  Source: [SDL_haptic.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1310) · [LMX adapter: io.lm2:2117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2117) · [SDL_haptic.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1330) · [LMX adapter: io.lm2:2117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c68448b042a02dca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetHapticGain](https://wiki.libsdl.org/SDL3/SDL_SetHapticGain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2040)

  Stop the haptic effect on its associated haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2040):**

  ```lm2
  io\input\sdl\StopHapticEffect(input_haptic input_effect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_RunHapticEffect
  sa: SDL_StopHapticEffects

  </details>

  **C implementation:** [SDL_haptic.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-631)

  Source: [SDL_haptic.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1264) · [LMX adapter: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2023) · [SDL_haptic.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1277) · [LMX adapter: io.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2023)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea0dbd71c3b9a824).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StopHapticEffect](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3116)

  Stop all the currently playing effects on a haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L3116):**

  ```lm2
  io\input\sdl\StopHapticEffects(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_RunHapticEffect
  sa: SDL_StopHapticEffect

  </details>

  **C implementation:** [SDL_haptic.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-796)

  Source: [SDL_haptic.h:1385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1385) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1397) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2897dcbc1a784f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StopHapticEffects](https://wiki.libsdl.org/SDL3/SDL_StopHapticEffects) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3123)

  Stop the simple rumble on a haptic device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L3123):**

  ```lm2
  io\input\sdl\StopHapticRumble(input_haptic)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_PlayHapticRumble

  </details>

  **C implementation:** [SDL_haptic.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-890)

  Source: [SDL_haptic.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1442) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081) · [SDL_haptic.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1453) · [LMX adapter: io.lm2:3081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3081)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ca6b3636c66a6d00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StopHapticRumble](https://wiki.libsdl.org/SDL3/SDL_StopHapticRumble) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2083)

  Update the properties of an effect.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L2083):**

  ```lm2
  io\input\sdl\UpdateHapticEffect(input_haptic input_effect input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Can be used dynamically, although behavior when dynamically changing
  direction may be strange. Specifically the effect may re-upload itself and
  start playing from the start. You also cannot change the type either when
  running SDL_UpdateHapticEffect().

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateHapticEffect
  sa: SDL_RunHapticEffect

  </details>

  **C implementation:** [SDL_haptic.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fhaptic%2FSDL_haptic.c&lang=en#line-576)

  Source: [SDL_haptic.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1218) · [LMX adapter: io.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2072) · [SDL_haptic.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_haptic.h&lang=en#line-1238) · [LMX adapter: io.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2072)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5648ddc92eeccdf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateHapticEffect](https://wiki.libsdl.org/SDL3/SDL_UpdateHapticEffect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1493)

  Add a callback to be triggered when an event is added to the event queue.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1493):**

  ```lm2
  io\input\sdl\AddEventWatch(input_filter input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `filter` will be called when an event happens, and its return value is
  ignored.

  **WARNING**: Be very careful of what you do in the event filter function,
  as it may run in a different thread!

  If the quit event is generated by a signal (e.g. SIGINT), it will bypass
  the internal queue and be delivered to the watch callback immediately, and
  arrive at the next event poll.

  Note: the callback is called for events posted by the user through
  SDL_PushEvent(), but not for disabled events, nor for events by a filter
  callback set with SDL_SetEventFilter(), nor for events posted by the user
  through SDL_PeepEvents().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_RemoveEventWatch
  sa: SDL_SetEventFilter

  </details>

  **C implementation:** [SDL_events.c:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1868)

  Source: [SDL_events.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1484) · [LMX adapter: io.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1484) · [SDL_events.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1514) · [LMX adapter: io.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ae8a6736044ea35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_AddEventWatch](https://wiki.libsdl.org/SDL3/SDL_AddEventWatch) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1332)

  Query the state of processing events by type.

  **Result:** true if the event is being processed, false otherwise.

  **Call shape [`SDL_EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1332):**

  ```lm2
  io\input\sdl\EventEnabled(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetEventEnabled

  </details>

  **C implementation:** [SDL_events.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1953)

  Source: [SDL_events.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1567) · [LMX adapter: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1325) · [SDL_events.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1579) · [LMX adapter: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_babbe865a77727f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EventEnabled](https://wiki.libsdl.org/SDL3/SDL_EventEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1505)

  Run a specific filter function on the current event queue, removing any events for which the filter returns false.

  **Call shape [`SDL_FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L1505):**

  ```lm2
  io\input\sdl\FilterEvents(input_filter input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See SDL_SetEventFilter() for more information. Unlike SDL_SetEventFilter(),
  this function does not change the filter permanently, it only uses the
  supplied filter until this function returns.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetEventFilter
  sa: SDL_SetEventFilter

  </details>

  **C implementation:** [SDL_events.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1878)

  Source: [SDL_events.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1533) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497) · [SDL_events.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1551) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_54c37e9e35951ec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FilterEvents](https://wiki.libsdl.org/SDL3/SDL_FilterEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1348)

  Clear events of a specific type from the event queue.

  **Call shape [`SDL_FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1348):**

  ```lm2
  io\input\sdl\FlushEvent(input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will unconditionally remove any events from the queue that match
  `type`. If you need to remove a range of event types, use SDL_FlushEvents()
  instead.

  It's also normal to just ignore events you don't care about in your event
  loop without calling this function.

  This function only affects currently queued events. If you want to make
  sure that all pending OS events are flushed, you can call SDL_PumpEvents()
  on the main thread immediately before the flush call.

  If you have user events with custom data that needs to be freed, you should
  use SDL_PeepEvents() to remove and clean up those events before calling
  this function.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_FlushEvents

  </details>

  **C implementation:** [SDL_events.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1250)

  Source: [SDL_events.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1206) · [LMX adapter: io.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1343) · [SDL_events.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1232) · [LMX adapter: io.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ea0394de74c562e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlushEvent](https://wiki.libsdl.org/SDL3/SDL_FlushEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1321)

  Clear events of a range of types from the event queue.

  **Call shape [`SDL_FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1321):**

  ```lm2
  io\input\sdl\FlushEvents(input_minType input_maxType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will unconditionally remove any events from the queue that are in the
  range of `minType` to `maxType`, inclusive. If you need to remove a single
  event type, use SDL_FlushEvent() instead.

  It's also normal to just ignore events you don't care about in your event
  loop without calling this function.

  This function only affects currently queued events. If you want to make
  sure that all pending OS events are flushed, you can call SDL_PumpEvents()
  on the main thread immediately before the flush call.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_FlushEvent

  </details>

  **C implementation:** [SDL_events.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1255)

  Source: [SDL_events.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1234) · [LMX adapter: io.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1315) · [SDL_events.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1259) · [LMX adapter: io.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf51a0522001531f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlushEvents](https://wiki.libsdl.org/SDL3/SDL_FlushEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1339)

  Check for the existence of a certain event type in the event queue.

  **Result:** true if events matching `type` are present, or false if events
  matching `type` are not present.

  **Call shape [`SDL_HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1339):**

  ```lm2
  io\input\sdl\HasEvent(input_type)
  ```

  <a id="worked-capi_065ff86cf84b71c3"></a>
  **LMX example · `SDL_HasEvent`**

  Record the answer from `HasEvent` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\HasEvent(givenType)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If you need to check for a range of event types, use SDL_HasEvents()
  instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasEvents

  </details>

  **C implementation:** [SDL_events.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1224)

  Source: [SDL_events.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1167) · [LMX adapter: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1325) · [SDL_events.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1183) · [LMX adapter: io.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1325)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_065ff86cf84b71c3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasEvent](https://wiki.libsdl.org/SDL3/SDL_HasEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1311)

  Check for the existence of certain event types in the event queue.

  **Result:** true if events with type >= `minType` and <= `maxType` are
  present, or false if not.

  **Call shape [`SDL_HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1311):**

  ```lm2
  io\input\sdl\HasEvents(input_minType input_maxType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you need to check for a single event type, use SDL_HasEvent() instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HasEvents

  </details>

  **C implementation:** [SDL_events.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1229)

  Source: [SDL_events.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1186) · [LMX adapter: io.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1303) · [SDL_events.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1204) · [LMX adapter: io.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d1fe25aee6f86df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HasEvents](https://wiki.libsdl.org/SDL3/SDL_HasEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1716)

  Check the event queue for messages and optionally return them.

  **Result:** the number of events actually stored or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L1716):**

  ```lm2
  io\input\sdl\PeepEvents(input_events input_numevents input_action input_minType input_maxType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  `action` may be any of the following:

  - `SDL_ADDEVENT`: up to `numevents` events will be added to the back of the
  event queue.
  - `SDL_PEEKEVENT`: `numevents` events at the front of the event queue,
  within the specified minimum and maximum type, will be returned to the
  caller and will _not_ be removed from the queue. If you pass NULL for
  `events`, then `numevents` is ignored and the total number of matching
  events will be returned.
  - `SDL_GETEVENT`: up to `numevents` events at the front of the event queue,
  within the specified minimum and maximum type, will be returned to the
  caller and will be removed from the queue.

  You may have to call SDL_PumpEvents() before calling this function.
  Otherwise, the events may not be ready to be filtered when you call
  SDL_PeepEvents().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PollEvent
  sa: SDL_PumpEvents
  sa: SDL_PushEvent

  </details>

  **C implementation:** [SDL_events.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1218)

  Source: [SDL_events.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1122) · [LMX adapter: io.lm2:1700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1700) · [SDL_events.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1164) · [LMX adapter: io.lm2:1700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1700)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e16c1015b65b7daa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PeepEvents](https://wiki.libsdl.org/SDL3/SDL_PeepEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2811)

  Poll for currently pending events.

  **Result:** true if this got an event or false if there are none available.

  **Call shape [`SDL_PollEvent`](../../docs/core_catalog/bindings/io.lm2#L2811):**

  ```lm2
  io\input\sdl\PollEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `event` is not NULL, the next event is removed from the queue and stored
  in the SDL_Event structure pointed to by `event`.

  If `event` is NULL, it simply returns true if there is an event in the
  queue, but will not remove it from the queue.

  As this function may implicitly call SDL_PumpEvents(), you can only call
  this function in the thread that initialized the video subsystem.

  SDL_PollEvent() is the favored way of receiving system events since it can
  be done from the main loop and does not suspend the main loop while waiting
  on an event to be posted.

  The common practice is to fully process the event queue once every frame,
  usually as a first step before updating the game's state:

  ```c
  while (game_is_still_running) {
  SDL_Event event;
  while (SDL_PollEvent(&event)) {  // poll until all events are handled!
  // decide what to do with this event.
  }

  // update game state, draw the current frame
  }
  ```

  Note that Windows (and possibly other platforms) has a quirk about how it
  handles events while dragging/resizing a window, which can cause this
  function to block for significant amounts of time. Technical explanations
  and solutions are discussed on the wiki:

  https://wiki.libsdl.org/SDL3/AppFreezeDuringDrag

  Public functions

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PushEvent
  sa: SDL_WaitEvent
  sa: SDL_WaitEventTimeout

  </details>

  **C implementation:** [SDL_events.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1550)

  Source: [SDL_events.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1548) · [SDL_events.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1261) · [LMX adapter: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f5292c08aae2ce79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PollEvent](https://wiki.libsdl.org/SDL3/SDL_PollEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2754)

  Pump the event loop, gathering events from the input devices.

  **Call shape [`SDL_PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2754):**

  ```lm2
  io\input\sdl\PumpEvents()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function updates the event queue and internal input device state.

  SDL_PumpEvents() gathers all the pending input information from devices and
  places it in the event queue. Without calls to SDL_PumpEvents() no events
  would ever be placed on the queue. Often the need for calls to
  SDL_PumpEvents() is hidden from the user since SDL_PollEvent() and
  SDL_WaitEvent() implicitly call SDL_PumpEvents(). However, if you are not
  polling or waiting for events (e.g. you are filtering them), then you must
  call SDL_PumpEvents() to force an event queue update.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PollEvent
  sa: SDL_WaitEvent

  </details>

  **C implementation:** [SDL_events.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1543)

  Source: [SDL_events.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1086) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743) · [SDL_events.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1106) · [LMX adapter: io.lm2:2743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2743)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_736c81f87746ff71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PumpEvents](https://wiki.libsdl.org/SDL3/SDL_PumpEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2819)

  Add an event to the event queue.

  **Result:** true on success, false if the event was filtered or on failure;
  call SDL_GetError() for more information. A common reason for
  error is the event queue being full.

  **Call shape [`SDL_PushEvent`](../../docs/core_catalog/bindings/io.lm2#L2819):**

  ```lm2
  io\input\sdl\PushEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The event queue can actually be used as a two way communication channel.
  Not only can events be read from the queue, but the user can also push
  their own events onto it. `event` is a pointer to the event structure you
  wish to push onto the queue. The event is copied into the queue, and the
  caller may dispose of the memory pointed to after SDL_PushEvent() returns.

  Note: Pushing device input events onto the queue doesn't modify the state
  of the device within SDL.

  Note: Events pushed onto the queue with SDL_PushEvent() get passed through
  the event filter but events added with SDL_PeepEvents() do not.

  For pushing application-specific events, please use SDL_RegisterEvents() to
  get an event type that does not conflict with other code that also wants
  its own custom event types.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PeepEvents
  sa: SDL_PollEvent
  sa: SDL_RegisterEvents

  </details>

  **C implementation:** [SDL_events.c:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1806)

  Source: [SDL_events.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1366) · [LMX adapter: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2804) · [SDL_events.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1398) · [LMX adapter: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1ea876a78131ed96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_PushEvent](https://wiki.libsdl.org/SDL3/SDL_PushEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1457)

  Allocate a set of user-defined events, and return the beginning event number for that set of events.

  **Result:** the beginning event number, or 0 if numevents is invalid or if
  there are not enough user-defined events left.

  **Call shape [`SDL_RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L1457):**

  ```lm2
  io\input\sdl\RegisterEvents(input_numevents)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PushEvent

  </details>

  **C implementation:** [SDL_events.c:1966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1966)

  Source: [SDL_events.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1581) · [LMX adapter: io.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1449) · [SDL_events.h:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1595) · [LMX adapter: io.lm2:1449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5dab8dfc6cadd020).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RegisterEvents](https://wiki.libsdl.org/SDL3/SDL_RegisterEvents) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1512)

  Remove an event watch callback added with SDL_AddEventWatch().

  **Call shape [`SDL_RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L1512):**

  ```lm2
  io\input\sdl\RemoveEventWatch(input_filter input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function takes the same input as SDL_AddEventWatch() to identify and
  delete the corresponding callback.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **C implementation:** [SDL_events.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1873)

  Source: [SDL_events.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1516) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497) · [SDL_events.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1531) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ea16714a2a148ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveEventWatch](https://wiki.libsdl.org/SDL3/SDL_RemoveEventWatch) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2827)

  Wait indefinitely for the next available event.

  **Result:** true on success or false if there was an error while waiting for
  events; call SDL_GetError() for more information.

  **Call shape [`SDL_WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L2827):**

  ```lm2
  io\input\sdl\WaitEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `event` is not NULL, the next event is removed from the queue and stored
  in the SDL_Event structure pointed to by `event`.

  As this function may implicitly call SDL_PumpEvents(), you can only call
  this function in the thread that initialized the video subsystem.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PollEvent
  sa: SDL_PushEvent
  sa: SDL_WaitEventTimeout

  </details>

  **C implementation:** [SDL_events.c:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1663)

  Source: [SDL_events.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1312) · [LMX adapter: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2804) · [SDL_events.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1334) · [LMX adapter: io.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b53ce09f63b4cb45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitEvent](https://wiki.libsdl.org/SDL3/SDL_WaitEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1695)

  Wait until the specified timeout (in milliseconds) for the next available event.

  **Result:** true if this got an event or false if the timeout elapsed without
  any events available.

  **Call shape [`SDL_WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L1695):**

  ```lm2
  io\input\sdl\WaitEventTimeout(input_event input_timeoutMS)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `event` is not NULL, the next event is removed from the queue and stored
  in the SDL_Event structure pointed to by `event`.

  As this function may implicitly call SDL_PumpEvents(), you can only call
  this function in the thread that initialized the video subsystem.

  The timeout is not guaranteed, the actual wait time could be longer due to
  system scheduling.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PollEvent
  sa: SDL_PushEvent
  sa: SDL_WaitEvent

  </details>

  **C implementation:** [SDL_events.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1668)

  Source: [SDL_events.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1336) · [LMX adapter: io.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1686) · [SDL_events.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1364) · [LMX adapter: io.lm2:1686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1686)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_063d8839948c4b71).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WaitEventTimeout](https://wiki.libsdl.org/SDL3/SDL_WaitEventTimeout) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `event`, `buf`, `buflen` | Event is the input event. GetEventDescription writes its description to buf of buflen bytes; GetWindowFromEvent returns its associated window. |
| `filter`, `userdata` | Output pointers for the installed event filter and its associated data. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2550)

  Generate an English description of an event.

  **Result:** number of bytes needed for the full string, not counting the
  null-terminator byte.

  **Call shape [`SDL_GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L2550):**

  ```lm2
  io\input\sdl\GetEventDescription(input_event input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will fill `buf` with a null-terminated string that might look
  something like this:

  ```
  SDL_EVENT_MOUSE_MOTION (timestamp=1140256324 windowid=2 which=0 state=0 x=492.99 y=139.09 xrel=52 yrel=6)
  ```

  The exact format of the string is not guaranteed; it is intended for
  logging purposes, to be read by a human, and not parsed by a computer.

  The returned value follows the same rules as SDL_snprintf(): `buf` will
  always be NULL-terminated (unless `buflen` is zero), and will be truncated
  if `buflen` is too small. The return code is the number of bytes needed for
  the complete string, not counting the NULL-terminator, whether the string
  was truncated or not. Unlike SDL_snprintf(), though, this function never
  returns -1.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_events.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-447)

  Source: [SDL_events.h:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1613) · [LMX adapter: io.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2539) · [SDL_events.h:1643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1643) · [LMX adapter: io.lm2:2539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-2539)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_81d73f4e47f0f154).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetEventDescription](https://wiki.libsdl.org/SDL3/SDL_GetEventDescription) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1681)

  Query the current event filter.

  **Result:** true on success or false if there is no event filter set.

  **Call shape [`SDL_GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1681):**

  ```lm2
  io\input\sdl\GetEventFilter(input_filter input_userdata)
  ```

  <a id="worked-capi_3c9c003237eaa239"></a>
  **LMX example · `SDL_GetEventFilter`**

  Record the answer from `GetEventFilter` and count true results.

  ```lm2
  matches :int 0
  flag :native_bool io\input\sdl\GetEventFilter(filter userdata)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function can be used to "chain" filters, by saving the existing filter
  before replacing it with a function that will call that saved filter.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetEventFilter

  </details>

  **C implementation:** [SDL_events.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1849)

  Source: [SDL_events.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1465) · [LMX adapter: io.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1672) · [SDL_events.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1482) · [LMX adapter: io.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1672)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c9c003237eaa239).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetEventFilter](https://wiki.libsdl.org/SDL3/SDL_GetEventFilter) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3389)

  Get window associated with an event.

  **Result:** the associated window on success or NULL if there is none.

  **Call shape [`SDL_GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L3389):**

  ```lm2
  io\input\sdl\GetWindowFromEvent(input_event)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PollEvent
  sa: SDL_WaitEvent
  sa: SDL_WaitEventTimeout

  </details>

  **C implementation:** [SDL_categories.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_categories.c&lang=en#line-192)

  Source: [SDL_events.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1597) · [LMX adapter: io.lm2:3382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3382) · [SDL_events.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1611) · [LMX adapter: io.lm2:3382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-3382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e890c010913ace3d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFromEvent](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromEvent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `enabled` | Type selects an SDL event type; enabled enables or disables its delivery. |
| `filter`, `userdata` | The new event filter and data for its calls; the filter decides whether to admit an event to the queue. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1651)

  Set the state of processing events by type.

  **Call shape [`SDL_SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1651):**

  ```lm2
  io\input\sdl\SetEventEnabled(input_type input_enabled)
  ```

  <a id="worked-capi_c7996478c1d2a781"></a>
  **LMX example · `SDL_SetEventEnabled`**

  Call `SetEventEnabled` only after a settings change.

  ```lm2
  if: settingsChanged
      io\input\sdl\SetEventEnabled(givenType enabled)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_EventEnabled

  </details>

  **C implementation:** [SDL_events.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1893)

  Source: [SDL_events.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1553) · [LMX adapter: io.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1644) · [SDL_events.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1565) · [LMX adapter: io.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7996478c1d2a781).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetEventEnabled](https://wiki.libsdl.org/SDL3/SDL_SetEventEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1519)

  Set up a filter to process all events before they are added to the internal event queue.

  **Call shape [`SDL_SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1519):**

  ```lm2
  io\input\sdl\SetEventFilter(input_filter input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you just want to see events without modifying them or preventing them
  from being queued, you should use SDL_AddEventWatch() instead.

  If the filter function returns true when called, then the event will be
  added to the internal queue. If it returns false, then the event will be
  dropped from the queue, but the internal state will still be updated. This
  allows selective filtering of dynamically arriving events.

  **WARNING**: Be very careful of what you do in the event filter function,
  as it may run in a different thread! The exception is handling of
  SDL_EVENT_WINDOW_EXPOSED, which is guaranteed to be sent from the OS on the
  main thread and you are expected to redraw your window in response to this
  event.

  On platforms that support it, if the quit event is generated by an
  interrupt signal (e.g. pressing Ctrl-C), it will be delivered to the
  application at the next event poll.

  Note: Disabled events never make it to the event filter function; see
  SDL_SetEventEnabled().

  Note: Events pushed onto the queue with SDL_PushEvent() get passed through
  the event filter, but events pushed onto the queue with SDL_PeepEvents() do
  not.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddEventWatch
  sa: SDL_SetEventEnabled
  sa: SDL_GetEventFilter
  sa: SDL_PeepEvents
  sa: SDL_PushEvent

  </details>

  **C implementation:** [SDL_events.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fevents%2FSDL_events.c&lang=en#line-1824)

  Source: [SDL_events.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1421) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497) · [SDL_events.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_events.h&lang=en#line-1463) · [LMX adapter: io.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fio.lm2&lang=en#line-1497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9a2221456648e6dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetEventFilter](https://wiki.libsdl.org/SDL3/SDL_SetEventFilter) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
