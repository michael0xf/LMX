# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\window`.

Create a window with dimensions and properties, then service events and update its state in response to the user. Position, visibility and display mode are separate settings; destroying the window ends the resource lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L14261) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Window creation and state](#purpose-lifecycle)
- [Size, position and display](#purpose-geometry)
- [Properties, title and decoration](#purpose-properties)
- [Events and platform environment](#purpose-events)

<a id="purpose-lifecycle"></a>
## Window creation and state

Creation returns a window object; its state controls visibility and interaction with the environment.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `w`, `h`, `flags`, `title` | The title, width/height in window coordinates and SDL_WindowFlags mask. |
| `parent`, `offset_x`, `offset_y` | A popup takes its parent window and an offset from that parent’s origin. |
| `props` | The property set for CreateWindowWithProperties. |
| `window` | The window for which an OpenGL context is created. |

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L15032)

  Create a child popup window of the specified parent window.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L15032):**

  ```lm2
  ui\window\sdl\CreatePopupWindow(input_parent input_offset_x input_offset_y input_w input_h input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2631)

  Source: [SDL_video.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1186) · [SDL_video.h:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4a398f50981b274).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreatePopupWindow](https://wiki.libsdl.org/SDL3/SDL_CreatePopupWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14809)

  Create a window with the specified dimensions and flags.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14809):**

  ```lm2
  ui\window\sdl\CreateWindow(input_title input_w input_h input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2616)

  Source: [SDL_video.h:1097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1097) · [SDL_video.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_023dfde9080721a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateWindow](https://wiki.libsdl.org/SDL3/SDL_CreateWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14515)

  Create a window with the specified properties.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14515):**

  ```lm2
  ui\window\sdl\CreateWindowWithProperties(input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2390)

  Source: [SDL_video.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1262) · [SDL_video.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de01ce8c18a99101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateWindowWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateWindowWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15546)

  Create an OpenGL context for an OpenGL window, and make it current.

  **Result:** the OpenGL context associated with `window` or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15546):**

  ```lm2
  ui\window\sdl\GL_CreateContext(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5425)

  Source: [SDL_video.h:3266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3266) · [SDL_video.h:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d535af6b551188c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_CreateContext](https://wiki.libsdl.org/SDL3/SDL_GL_CreateContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | The window, its surface or the OpenGL context released by the corresponding Destroy function. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | The nearest-fullscreen-mode query takes a display, dimensions and refresh rate in hertz. The flag includes high-density modes; closest receives the found mode. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15785)

  Destroy a window.

  **Call shape [`SDL_DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15785):**

  ```lm2
  ui\window\sdl\DestroyWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4518)

  Source: [SDL_video.h:2998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2998) · [SDL_video.h:3018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3018)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff413660a8ba1d71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyWindow](https://wiki.libsdl.org/SDL3/SDL_DestroyWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15659)

  Destroy the surface associated with the window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15659):**

  ```lm2
  ui\window\sdl\DestroyWindowSurface(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3777)

  Source: [SDL_video.h:2533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2533) · [SDL_video.h:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e7403f779159b36).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyWindowSurface](https://wiki.libsdl.org/SDL3/SDL_DestroyWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14463)

  Delete an OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14463):**

  ```lm2
  ui\window\sdl\GL_DestroyContext(input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5636)

  Source: [SDL_video.h:3473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3473) · [SDL_video.h:3486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3486)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_841dc1780a6cd5c1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_DestroyContext](https://wiki.libsdl.org/SDL3/SDL_GL_DestroyContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14707)

  Get the closest match to the requested display mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14707):**

  ```lm2
  ui\window\sdl\GetClosestFullscreenDisplayMode(input_displayID input_w input_h input_refresh_rate input_include_high_density_modes input_closest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1373)

  Source: [SDL_video.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L835) · [SDL_video.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f060c7c63ad7d668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClosestFullscreenDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetClosestFullscreenDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

Window selects the window for a keyboard/mouse-grab or parent query. GetGrabbedWindow takes no arguments and returns the grabbed window.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15472)

  Get the window that currently has an input grab enabled.

  **Result:** the window if input is grabbed or NULL otherwise.

  **Call shape [`SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15472):**

  ```lm2
  ui\window\sdl\GetGrabbedWindow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4092)

  Source: [SDL_video.h:2633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2633) · [SDL_video.h:2645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2645)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b5eaa71ae5abe42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGrabbedWindow](https://wiki.libsdl.org/SDL3/SDL_GetGrabbedWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15673)

  Get a window's keyboard grab mode.

  **Result:** true if keyboard is grabbed, and false otherwise.

  **Call shape [`SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15673):**

  ```lm2
  ui\window\sdl\GetWindowKeyboardGrab(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4080)

  Source: [SDL_video.h:2602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2602) · [SDL_video.h:2614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e246742a18fbcf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowKeyboardGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15680)

  Get a window's mouse grab mode.

  **Result:** true if mouse is grabbed, and false otherwise.

  **Call shape [`SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15680):**

  ```lm2
  ui\window\sdl\GetWindowMouseGrab(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4086)

  Source: [SDL_video.h:2616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2616) · [SDL_video.h:2631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2631)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_337f2c18ea84971a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15498)

  Get parent of a window.

  **Result:** the parent of the window on success or NULL if the window has no
  parent.

  **Call shape [`SDL_GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15498):**

  ```lm2
  ui\window\sdl\GetWindowParent(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2908)

  Source: [SDL_video.h:1486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1486) · [SDL_video.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1499)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cca8153f89a9b5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowParent](https://wiki.libsdl.org/SDL3/SDL_GetWindowParent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to show, hide, minimize, maximize or raise. |
| `x`, `y` | The input system-menu position in window-client coordinates. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15687)

  Hide a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15687):**

  ```lm2
  ui\window\sdl\HideWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3451)

  Source: [SDL_video.h:2201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2201) · [SDL_video.h:2215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2215)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b9e9b998bc06d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HideWindow](https://wiki.libsdl.org/SDL3/SDL_HideWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15694)

  Request that the window be made as large as possible.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15694):**

  ```lm2
  ui\window\sdl\MaximizeWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3499)

  Source: [SDL_video.h:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2237) · [SDL_video.h:2269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2269)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e9fe59da07f791d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MaximizeWindow](https://wiki.libsdl.org/SDL3/SDL_MaximizeWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15701)

  Request that the window be minimized to an iconic representation.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15701):**

  ```lm2
  ui\window\sdl\MinimizeWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3522)

  Source: [SDL_video.h:2271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2271) · [SDL_video.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9718a8ab7633345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MinimizeWindow](https://wiki.libsdl.org/SDL3/SDL_MinimizeWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15708)

  Request that a window be raised above other windows and gain the input focus.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15708):**

  ```lm2
  ui\window\sdl\RaiseWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3486)

  Source: [SDL_video.h:2217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2217) · [SDL_video.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2235)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e38566175c5660fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RaiseWindow](https://wiki.libsdl.org/SDL3/SDL_RaiseWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15715)

  Request that the size and position of a minimized or maximized window be restored.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15715):**

  ```lm2
  ui\window\sdl\RestoreWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3541)

  Source: [SDL_video.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2300) · [SDL_video.h:2328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2328)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d09e807a252ac5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RestoreWindow](https://wiki.libsdl.org/SDL3/SDL_RestoreWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15722)

  Show a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15722):**

  ```lm2
  ui\window\sdl\ShowWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3417)

  Source: [SDL_video.h:2185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2185) · [SDL_video.h:2199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2199)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f52ea02984bb1240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowWindow](https://wiki.libsdl.org/SDL3/SDL_ShowWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L15009)

  Display the system-level window menu.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L15009):**

  ```lm2
  ui\window\sdl\ShowWindowSystemMenu(input_window input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:6146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6146)

  Source: [SDL_video.h:2794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2794) · [SDL_video.h:2817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2817)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c67db06a54d9ca5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowWindowSystemMenu](https://wiki.libsdl.org/SDL3/SDL_ShowWindowSystemMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to modify. |
| `focusable`, `grabbed`, `modal` | Enables focusability, input grabbing or window modality. |
| `parent` | The new parent window. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L15072)

  Set whether the window may have input focus.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L15072):**

  ```lm2
  ui\window\sdl\SetWindowFocusable(input_window input_focusable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3928)

  Source: [SDL_video.h:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2779) · [SDL_video.h:2791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e6043d29c43f9a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFocusable](https://wiki.libsdl.org/SDL3/SDL_SetWindowFocusable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15098)

  Set a window's keyboard grab mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15098):**

  ```lm2
  ui\window\sdl\SetWindowKeyboardGrab(input_window input_grabbed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4020)

  Source: [SDL_video.h:2549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2549) · [SDL_video.h:2580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2580)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7bc6ee5f30ebef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowKeyboardGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L15119)

  Toggle the state of the window as modal.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L15119):**

  ```lm2
  ui\window\sdl\SetWindowModal(input_window input_modal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3859)

  Source: [SDL_video.h:2759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2759) · [SDL_video.h:2777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d2e4dc0d4be9370).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowModal](https://wiki.libsdl.org/SDL3/SDL_SetWindowModal) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15106)

  Set a window's mouse grab mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15106):**

  ```lm2
  ui\window\sdl\SetWindowMouseGrab(input_window input_grabbed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4050)

  Source: [SDL_video.h:2582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2582) · [SDL_video.h:2600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69342061965229f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowMouseGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15511)

  Set the window as a child of a parent window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15511):**

  ```lm2
  ui\window\sdl\SetWindowParent(input_window input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3827)

  Source: [SDL_video.h:2725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2725) · [SDL_video.h:2757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2757)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7a6a7646195ac319).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowParent](https://wiki.libsdl.org/SDL3/SDL_SetWindowParent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-geometry"></a>
## Size, position and display

Size, position and display mode change independently and can produce window events.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `displayID`, `window` | The display or window whose properties are queried. |
| `rect`, `point` | GetDisplayForPoint/Rect reads an input point/rectangle; GetDisplayBounds/UsableBounds writes the display bounds through rect. |
| `count` | The output number of displays or modes in the returned array. |
| `w`, `h`, `x`, `y` | Output window position and dimensions. GetWindowSize uses window coordinates; GetWindowSizeInPixels uses image pixels. Minimum/MaximumSize returns dimension limits. |
| `top`, `left`, `bottom`, `right` | The output window-border sizes on four sides. |
| `min_aspect`, `max_aspect` | The output minimum/maximum width-to-height ratios. |

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15390)

  Get the currently active EGL display.

  **Result:** the currently active EGL display or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15390):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentDisplay()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5532)

  Source: [SDL_video.h:3340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3340) · [SDL_video.h:3350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72faf260f4486b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetCurrentDisplay](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentDisplay) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14334)

  Get information about the current display mode.

  **Result:** a pointer to the desktop display mode or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14334):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayMode(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1506)

  Source: [SDL_video.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L887) · [SDL_video.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b9fbc9d4969798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14282)

  Get the orientation of a display.

  **Result:** the SDL_DisplayOrientation enum value of the display, or
  `SDL_ORIENTATION_UNKNOWN` if it isn't available.

  **Call shape [`SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14282):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayOrientation(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1137)

  Source: [SDL_video.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L765) · [SDL_video.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06e9a7ceab845cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayOrientation) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14341)

  Get information about the desktop's display mode.

  **Result:** a pointer to the desktop display mode or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14341):**

  ```lm2
  ui\window\sdl\GetDesktopDisplayMode(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1480)

  Source: [SDL_video.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L866) · [SDL_video.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L885)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c700ef21b03addd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDesktopDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetDesktopDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14721)

  Get the desktop area represented by a display.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14721):**

  ```lm2
  ui\window\sdl\GetDisplayBounds(input_displayID input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1062)

  Source: [SDL_video.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L704) · [SDL_video.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b8672daaaf9e86b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayBounds) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14323)

  Get the content scale of a display.

  **Result:** the content scale of the display, or 0.0f on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14323):**

  ```lm2
  ui\window\sdl\GetDisplayContentScale(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1168)

  Source: [SDL_video.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L780) · [SDL_video.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L805)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30355be41360f7d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayContentScale](https://wiki.libsdl.org/SDL3/SDL_GetDisplayContentScale) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15798)

  Get the display containing a point.

  **Result:** the instance ID of the display containing the point or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15798):**

  ```lm2
  ui\window\sdl\GetDisplayForPoint(input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1667)

  Source: [SDL_video.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L908) · [SDL_video.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cdd8d01abcbd90c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForPoint](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForPoint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15811)

  Get the display primarily containing a rect.

  **Result:** the instance ID of the display entirely containing the rect or
  closest to the center of the rect on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15811):**

  ```lm2
  ui\window\sdl\GetDisplayForRect(input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1677)

  Source: [SDL_video.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L924) · [SDL_video.h:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b97440953db9e8dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForRect](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15523)

  Get the display associated with a window.

  **Result:** the instance ID of the display containing the center of the window
  on success or 0 on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15523):**

  ```lm2
  ui\window\sdl\GetDisplayForWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1779)

  Source: [SDL_video.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L941) · [SDL_video.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d616e9acb36dbb47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForWindow](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14312)

  Get the name of a display in UTF-8 encoding.

  **Result:** the name of a display or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14312):**

  ```lm2
  ui\window\sdl\GetDisplayName(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1053)

  Source: [SDL_video.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L689) · [SDL_video.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a51d626bfb83376).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayName](https://wiki.libsdl.org/SDL3/SDL_GetDisplayName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14301)

  Get the properties associated with a display.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14301):**

  ```lm2
  ui\window\sdl\GetDisplayProperties(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1041)

  Source: [SDL_video.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L646) · [SDL_video.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L682)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f6bd8ae3306c463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayProperties](https://wiki.libsdl.org/SDL3/SDL_GetDisplayProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14729)

  Get the usable desktop area represented by a display, in screen coordinates.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14729):**

  ```lm2
  ui\window\sdl\GetDisplayUsableBounds(input_displayID input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1098)

  Source: [SDL_video.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L724) · [SDL_video.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f84fa401fe090958).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayUsableBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayUsableBounds) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15824)

  Get a list of currently connected displays.

  **Result:** a 0 terminated array of display instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15824):**

  ```lm2
  ui\window\sdl\GetDisplays(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-952)

  Source: [SDL_video.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L617) · [SDL_video.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2a5ec93014679e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplays](https://wiki.libsdl.org/SDL3/SDL_GetDisplays) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14744)

  Get a list of fullscreen display modes available on a display.

  **Result:** a NULL terminated array of display mode pointers or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14744):**

  ```lm2
  ui\window\sdl\GetFullscreenDisplayModes(input_displayID input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1337)

  Source: [SDL_video.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L807) · [SDL_video.h:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L833)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_491e4f3223c407fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetFullscreenDisplayModes](https://wiki.libsdl.org/SDL3/SDL_GetFullscreenDisplayModes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14290)

  Get the orientation of a display when it is unrotated.

  **Result:** the SDL_DisplayOrientation enum value of the display, or
  `SDL_ORIENTATION_UNKNOWN` if it isn't available.

  **Call shape [`SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14290):**

  ```lm2
  ui\window\sdl\GetNaturalDisplayOrientation(input_displayID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1123)

  Source: [SDL_video.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L750) · [SDL_video.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a592e68b39b081f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNaturalDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetNaturalDisplayOrientation) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15370)

  Return the primary display.

  **Result:** the instance ID of the primary display on success or 0 on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15370):**

  ```lm2
  ui\window\sdl\GetPrimaryDisplay()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1000)

  Source: [SDL_video.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L632) · [SDL_video.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a746365da23e44b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrimaryDisplay](https://wiki.libsdl.org/SDL3/SDL_GetPrimaryDisplay) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15250)

  Get the aspect ratio of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15250):**

  ```lm2
  ui\window\sdl\GetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3261)

  Source: [SDL_video.h:1939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1939) · [SDL_video.h:1956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7db6c8d5bdb4fee9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_GetWindowAspectRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15343)

  Get the size of a window's borders (decorations) around the client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15343):**

  ```lm2
  ui\window\sdl\GetWindowBordersSize(input_window input_top input_left input_bottom input_right)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3274)

  Source: [SDL_video.h:1958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1958) · [SDL_video.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77717943efe3a5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowBordersSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowBordersSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15625)

  Get the content display scale relative to a window's pixel size.

  **Result:** the display scale, or 0.0f on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15625):**

  ```lm2
  ui\window\sdl\GetWindowDisplayScale(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1888)

  Source: [SDL_video.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L977) · [SDL_video.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L999)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ff2bc7f845bb541).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowDisplayScale](https://wiki.libsdl.org/SDL3/SDL_GetWindowDisplayScale) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15765)

  Query the display mode to use when a window is visible at fullscreen.

  **Result:** a pointer to the exclusive fullscreen mode to use or NULL for
  borderless fullscreen desktop mode.

  **Call shape [`SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15765):**

  ```lm2
  ui\window\sdl\GetWindowFullscreenMode(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2175)

  Source: [SDL_video.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1036) · [SDL_video.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1050)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b12e3e45816fdc97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowFullscreenMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15281)

  Get the maximum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15281):**

  ```lm2
  ui\window\sdl\GetWindowMaximumSize(input_window input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3405)

  Source: [SDL_video.h:2071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2071) · [SDL_video.h:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2089)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce42093aaeb7f826).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMaximumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15290)

  Get the minimum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15290):**

  ```lm2
  ui\window\sdl\GetWindowMinimumSize(input_window input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3365)

  Source: [SDL_video.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2033) · [SDL_video.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2051)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6904f77eef42e31e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMinimumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15640)

  Get the pixel density of a window.

  **Result:** the pixel density or 0.0f on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15640):**

  ```lm2
  ui\window\sdl\GetWindowPixelDensity(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1874)

  Source: [SDL_video.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L958) · [SDL_video.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L975)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65e799da9737669e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPixelDensity](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelDensity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15558)

  Get the pixel format associated with the window.

  **Result:** the pixel format of the window on success or
  SDL_PIXELFORMAT_UNKNOWN on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15558):**

  ```lm2
  ui\window\sdl\GetWindowPixelFormat(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2196)

  Source: [SDL_video.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1067) · [SDL_video.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aba345eda646e2f8).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15323)

  Get the position of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15323):**

  ```lm2
  ui\window\sdl\GetWindowPosition(input_window input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3065)

  Source: [SDL_video.h:1790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1790) · [SDL_video.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d821793db4a89fb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_GetWindowPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15299)

  Get the size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15299):**

  ```lm2
  ui\window\sdl\GetWindowSize(input_window input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3232)

  Source: [SDL_video.h:1852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1852) · [SDL_video.h:1874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1874)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5fe9df4ba01957f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15308)

  Get the size of a window's client area, in pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15308):**

  ```lm2
  ui\window\sdl\GetWindowSizeInPixels(input_window input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3303)

  Source: [SDL_video.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1995) · [SDL_video.h:2013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2013)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f70f579b027cddee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSizeInPixels](https://wiki.libsdl.org/SDL3/SDL_GetWindowSizeInPixels) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose position and dimensions are set. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Input position, size and size limits in window coordinates. X/y also accept SDL_WINDOWPOS_CENTERED and SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Width-to-height ratio limits; 0 removes the corresponding limit. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Flags for borders, resizing and fullscreen. Mode selects the display’s fullscreen mode; NULL uses the desktop mode. |

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14925)

  Request that the aspect ratio of a window's client area be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14925):**

  ```lm2
  ui\window\sdl\SetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3244)

  Source: [SDL_video.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1898) · [SDL_video.h:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1937)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05f5e9aa2251169).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_SetWindowAspectRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L15046)

  Set the border state of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L15046):**

  ```lm2
  ui\window\sdl\SetWindowBordered(input_window input_bordered)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3114)

  Source: [SDL_video.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2091) · [SDL_video.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2111)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ee2552cbd3a9129).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowBordered](https://wiki.libsdl.org/SDL3/SDL_SetWindowBordered) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L15085)

  Request that the window's fullscreen state be changed.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L15085):**

  ```lm2
  ui\window\sdl\SetWindowFullscreen(input_window input_fullscreen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3560)

  Source: [SDL_video.h:2330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2330) · [SDL_video.h:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9eb72915c3d087f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFullscreen](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15202)

  Set the display mode to use when a window is visible and fullscreen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15202):**

  ```lm2
  ui\window\sdl\SetWindowFullscreenMode(input_window input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2137)

  Source: [SDL_video.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1001) · [SDL_video.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_266fbb9e25c78513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreenMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14955)

  Set the maximum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14955):**

  ```lm2
  ui\window\sdl\SetWindowMaximumSize(input_window input_max_w input_max_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3377)

  Source: [SDL_video.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2053) · [SDL_video.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2069)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8df228192c58f725).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMaximumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14970)

  Set the minimum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14970):**

  ```lm2
  ui\window\sdl\SetWindowMinimumSize(input_window input_min_w input_min_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3338)

  Source: [SDL_video.h:2015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2015) · [SDL_video.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2031)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fdd4c63733202b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMinimumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15000)

  Request that the window's position be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15000):**

  ```lm2
  ui\window\sdl\SetWindowPosition(input_window input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2987)

  Source: [SDL_video.h:1749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1749) · [SDL_video.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1788)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c898a040f733c627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_SetWindowPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L15145)

  Set the user-resizable state of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L15145):**

  ```lm2
  ui\window\sdl\SetWindowResizable(input_window input_resizable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3137)

  Source: [SDL_video.h:2113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2113) · [SDL_video.h:2133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21ed464e78fa040d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowResizable](https://wiki.libsdl.org/SDL3/SDL_SetWindowResizable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14985)

  Request that the size of a window's client area be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14985):**

  ```lm2
  ui\window\sdl\SetWindowSize(input_window input_w input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3184)

  Source: [SDL_video.h:1815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1815) · [SDL_video.h:1850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9520de41834a2f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-properties"></a>
## Properties, title and decoration

Properties change the title, constraints and appearance of an existing window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose flags, title, opacity, progress or surface is queried. GetSystemTheme takes no arguments. |
| `vsync` | The output surface vertical-sync interval. |

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15534)

  Get the EGL surface associated with the window.

  **Result:** the EGLSurface pointer associated with the window, or NULL on
  failure.

  **Call shape [`SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15534):**

  ```lm2
  ui\window\sdl\EGL_GetWindowSurface(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5568)

  Source: [SDL_video.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3364) · [SDL_video.h:3375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3375)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a1b1b4ad2988a0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_EGL_GetWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15410)

  Get the current system theme.

  **Result:** the current system theme, light, dark, or unknown.

  **Call shape [`SDL_GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15410):**

  ```lm2
  ui\window\sdl\GetSystemTheme()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-787)

  Source: [SDL_video.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L606) · [SDL_video.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90e5604348a9e346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSystemTheme](https://wiki.libsdl.org/SDL3/SDL_GetSystemTheme) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15592)

  Get the window flags.

  **Result:** a mask of the SDL_WindowFlags associated with `window`.

  **Call shape [`SDL_GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15592):**

  ```lm2
  ui\window\sdl\GetWindowFlags(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2925)

  Source: [SDL_video.h:1668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1668) · [SDL_video.h:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8584ef9c2878d3fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFlags](https://wiki.libsdl.org/SDL3/SDL_GetWindowFlags) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15633)

  Get the opacity of a window.

  **Result:** the opacity, (0.0f - transparent, 1.0f - opaque), or -1.0f on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15633):**

  ```lm2
  ui\window\sdl\GetWindowOpacity(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3820)

  Source: [SDL_video.h:2707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2707) · [SDL_video.h:2723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2723)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f8234fb42b6b755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_GetWindowOpacity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15570)

  Get the state of the progress bar for the given window’s taskbar icon.

  **Result:** the progress state, or `SDL_PROGRESS_STATE_INVALID` on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15570):**

  ```lm2
  ui\window\sdl\GetWindowProgressState(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4208)

  Source: [SDL_video.h:2957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2957) · [SDL_video.h:2968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2968)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826320b2e9fe1c91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15648)

  Get the value of the progress bar for the given window’s taskbar icon.

  **Result:** the progress value in the range of [0.0f - 1.0f], or -1.0f on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15648):**

  ```lm2
  ui\window\sdl\GetWindowProgressValue(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4234)

  Source: [SDL_video.h:2985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2985) · [SDL_video.h:2996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcb5a97fd6a402fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressValue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15581)

  Get the properties associated with a window.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15581):**

  ```lm2
  ui\window\sdl\GetWindowProperties(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2915)

  Source: [SDL_video.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1501) · [SDL_video.h:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bef16e475916e914).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProperties](https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15754)

  Get the SDL surface associated with the window.

  **Result:** the surface associated with the window, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15754):**

  ```lm2
  ui\window\sdl\GetWindowSurface(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3710)

  Source: [SDL_video.h:2408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2408) · [SDL_video.h:2435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27279b020fe1b8e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15265)

  Get VSync for the window surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15265):**

  ```lm2
  ui\window\sdl\GetWindowSurfaceVSync(input_window input_vsync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3740)

  Source: [SDL_video.h:2466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2466) · [SDL_video.h:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ebc3e4c6c462dd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurfaceVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15614)

  Get the title of a window.

  **Result:** the title of the window in UTF-8 format or "" if there is no
  title.

  **Call shape [`SDL_GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15614):**

  ```lm2
  ui\window\sdl\GetWindowTitle(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2957)

  Source: [SDL_video.h:1707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1707) · [SDL_video.h:1720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ad7fc5d66b525a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowTitle](https://wiki.libsdl.org/SDL3/SDL_GetWindowTitle) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `icon`, `shape`, `title` | The window and its new title, icon image or shape. Shape = NULL removes the assigned shape. |
| `opacity` | Opacity from 0 for fully transparent to 1 for opaque. |
| `state`, `value` | SDL_ProgressState selects the system task-progress state; value supplies progress from 0 to 1. |
| `vsync` | The surface vertical-sync interval: 0 disables waiting; 1 updates each refresh cycle. |

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L15173)

  Set the icon for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L15173):**

  ```lm2
  ui\window\sdl\SetWindowIcon(input_window input_icon)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2964)

  Source: [SDL_video.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1722) · [SDL_video.h:1747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1747)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44eebe73bcbbbac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowIcon](https://wiki.libsdl.org/SDL3/SDL_SetWindowIcon) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14895)

  Set the opacity for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14895):**

  ```lm2
  ui\window\sdl\SetWindowOpacity(input_window input_opacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3796)

  Source: [SDL_video.h:2686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2686) · [SDL_video.h:2705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2705)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_891b9ba628659153).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_SetWindowOpacity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14867)

  Sets the state of the progress bar for the given window’s taskbar icon.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14867):**

  ```lm2
  ui\window\sdl\SetWindowProgressState(input_window input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4188)

  Source: [SDL_video.h:2942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2942) · [SDL_video.h:2955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2955)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc31e7632f2bc450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14909)

  Sets the value of the progress bar for the given window’s taskbar icon.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14909):**

  ```lm2
  ui\window\sdl\SetWindowProgressValue(input_window input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4216)

  Source: [SDL_video.h:2970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2970) · [SDL_video.h:2983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9350cb957ccaf223).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressValue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L15186)

  Set the shape of a transparent window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L15186):**

  ```lm2
  ui\window\sdl\SetWindowShape(input_window input_shape)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6173)

  Source: [SDL_video.h:2900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2900) · [SDL_video.h:2926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38c675e045efb8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowShape](https://wiki.libsdl.org/SDL3/SDL_SetWindowShape) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14939)

  Toggle VSync for the window surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14939):**

  ```lm2
  ui\window\sdl\SetWindowSurfaceVSync(input_window input_vsync)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3730)

  Source: [SDL_video.h:2437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2437) · [SDL_video.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b964f5595c0ea8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_SetWindowSurfaceVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14881)

  Set the title of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14881):**

  ```lm2
  ui\window\sdl\SetWindowTitle(input_window input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2932)

  Source: [SDL_video.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1689) · [SDL_video.h:1705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1705)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c88436d0a89c7f8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowTitle](https://wiki.libsdl.org/SDL3/SDL_SetWindowTitle) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose software surface is updated or checked. |
| `rects`, `numrects` | The input array of numrects changed surface rectangles. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15736)

  Copy the window surface to the screen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15736):**

  ```lm2
  ui\window\sdl\UpdateWindowSurface(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3750)

  Source: [SDL_video.h:2483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2483) · [SDL_video.h:2502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2502)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a3a37802ea5bbb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateWindowSurface](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15234)

  Copy areas of the window surface to the screen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15234):**

  ```lm2
  ui\window\sdl\UpdateWindowSurfaceRects(input_window input_rects input_numrects)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3763)

  Source: [SDL_video.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2504) · [SDL_video.h:2531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66b7a3606367d4e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateWindowSurfaceRects](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurfaceRects) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15743)

  Return whether the window has a surface associated with it.

  **Result:** true if there is a surface associated with the window, or false
  otherwise.

  **Call shape [`SDL_WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15743):**

  ```lm2
  ui\window\sdl\WindowHasSurface(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3703)

  Source: [SDL_video.h:2393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2393) · [SDL_video.h:2406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2406)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b42b46f466d7ec0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WindowHasSurface](https://wiki.libsdl.org/SDL3/SDL_WindowHasSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

<a id="purpose-events"></a>
## Events and platform environment

Events connect a window with input and platform-state changes.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `platformAttribCallback`, `surfaceAttribCallback`, `contextAttribCallback`, `userdata` | The callbacks provide extra EGL display/surface/context attributes and receive userdata. |
| `attr`, `value`, `interval` | GL attr selects the attribute and value supplies its value. Interval sets OpenGL buffer-swap timing: 0 without waiting, 1 each refresh cycle. |
| `window`, `on_top`, `fill` | Window is the target; on_top keeps it above others, and fill permits it to fill the browser document. |
| `callback`, `callback_data` | The hit-test handler receives a window position and callback_data and determines that area’s action. |
| `rect` | The input rectangle constraining the mouse inside the window; NULL removes the constraint. |

EnableScreenSaver/DisableScreenSaver/ScreenSaverEnabled take no arguments and control the system screen saver.

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15440)

  Prevent the screen from being blanked by a screen saver.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15440):**

  ```lm2
  ui\window\sdl\DisableScreenSaver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4656)

  Source: [SDL_video.h:3054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3054) · [SDL_video.h:3073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3073)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f7e30298aff23c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DisableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_DisableScreenSaver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14763)

  Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.

  **Call shape [`SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14763):**

  ```lm2
  ui\window\sdl\EGL_SetAttributeCallbacks(input_platformAttribCallback input_surfaceAttribCallback input_contextAttribCallback input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4951)

  Source: [SDL_video.h:3377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3377) · [SDL_video.h:3397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3397)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_609bf7c5e3fe44b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_SetAttributeCallbacks](https://wiki.libsdl.org/SDL3/SDL_EGL_SetAttributeCallbacks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15447)

  Allow the screen to be blanked by a screen saver.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15447):**

  ```lm2
  ui\window\sdl\EnableScreenSaver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4640)

  Source: [SDL_video.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3039) · [SDL_video.h:3052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3052)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58bc677efcf4c2a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_EnableScreenSaver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14777)

  Set an OpenGL window attribute before window creation.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14777):**

  ```lm2
  ui\window\sdl\GL_SetAttribute(input_attr input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5026)

  Source: [SDL_video.h:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3225) · [SDL_video.h:3246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3246)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ded2a9d2bd1e1228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_SetAttribute) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14684)

  Set the swap interval for the current OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14684):**

  ```lm2
  ui\window\sdl\GL_SetSwapInterval(input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5589)

  Source: [SDL_video.h:3401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3401) · [SDL_video.h:3430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b81c4a5c435e9ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_SetSwapInterval) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15454)

  Check whether the screensaver is currently enabled.

  **Result:** true if the screensaver is enabled, false if it is disabled.

  **Call shape [`SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15454):**

  ```lm2
  ui\window\sdl\ScreenSaverEnabled()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4632)

  Source: [SDL_video.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3021) · [SDL_video.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3037)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11554770d5bea874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ScreenSaverEnabled](https://wiki.libsdl.org/SDL3/SDL_ScreenSaverEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L15132)

  Set the window to always be above the others.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L15132):**

  ```lm2
  ui\window\sdl\SetWindowAlwaysOnTop(input_window input_on_top)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3161)

  Source: [SDL_video.h:2135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2135) · [SDL_video.h:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8002cd5e2b4fe0c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowAlwaysOnTop](https://wiki.libsdl.org/SDL3/SDL_SetWindowAlwaysOnTop) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L15059)

  Set the window to fill the current document space (Emscripten only).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L15059):**

  ```lm2
  ui\window\sdl\SetWindowFillDocument(input_window input_fill)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3948)

  Source: [SDL_video.h:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2154) · [SDL_video.h:2183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_104edc2e65daf1c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFillDocument](https://wiki.libsdl.org/SDL3/SDL_SetWindowFillDocument) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14853)

  Provide a callback that decides if a window region has special properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14853):**

  ```lm2
  ui\window\sdl\SetWindowHitTest(input_window input_callback input_callback_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6159)

  Source: [SDL_video.h:2856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2856) · [SDL_video.h:2898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2898)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1177b1ff1001b4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowHitTest](https://wiki.libsdl.org/SDL3/SDL_SetWindowHitTest) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15217)

  Confines the cursor to the specified area of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15217):**

  ```lm2
  ui\window\sdl\SetWindowMouseRect(input_window input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4102)

  Source: [SDL_video.h:2647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2647) · [SDL_video.h:2667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2667)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4bb81d29e0a1ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMouseRect](https://wiki.libsdl.org/SDL3/SDL_SetWindowMouseRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `proc` | The OpenGL/EGL function name whose address is requested. |
| `attr`, `value`, `interval` | GetAttribute writes the selected attr value through value; GetSwapInterval writes the swap interval through interval. |
| `index`, `id`, `window` | Index selects a video driver; id is an SDL_WindowID used to find a window. Window selects the target for other queries. |
| `size`, `rect`, `count` | ICCProfile writes the returned profile’s byte length through size. SafeArea fills rect; GetWindows writes the window count through count. |

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15380)

  Get the currently active EGL config.

  **Result:** the currently active EGL config or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15380):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentConfig()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5550)

  Source: [SDL_video.h:3352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3352) · [SDL_video.h:3362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3362)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c6d1553b07caaba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetCurrentConfig](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentConfig) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14652)

  Get an EGL library function by name.

  **Result:** a pointer to the named EGL function. The returned pointer should
  be cast to the appropriate function signature.

  **Call shape [`SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14652):**

  ```lm2
  ui\window\sdl\EGL_GetProcAddress(input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4780)

  Source: [SDL_video.h:3160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3160) · [SDL_video.h:3177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3177)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8628d86f9a1f5105).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_EGL_GetProcAddress) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14791)

  Get the actual value for an attribute from the current context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14791):**

  ```lm2
  ui\window\sdl\GL_GetAttribute(input_attr input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5144)

  Source: [SDL_video.h:3248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3248) · [SDL_video.h:3264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90a4b122207659ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_GetAttribute) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15400)

  Get the currently active OpenGL context.

  **Result:** the currently active OpenGL context or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15400):**

  ```lm2
  ui\window\sdl\GL_GetCurrentContext()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:5523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5523)

  Source: [SDL_video.h:3326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3326) · [SDL_video.h:3338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0169c8e48f0b40a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetCurrentContext](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15465)

  Get the currently active OpenGL window.

  **Result:** the currently active OpenGL window on success or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15465):**

  ```lm2
  ui\window\sdl\GL_GetCurrentWindow()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:5514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5514)

  Source: [SDL_video.h:3314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3314) · [SDL_video.h:3324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce73d5d4f9e35ceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetCurrentWindow](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14660)

  Get an OpenGL function by name.

  **Result:** a pointer to the named OpenGL function. The returned pointer
  should be cast to the appropriate function signature.

  **Call shape [`SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14660):**

  ```lm2
  ui\window\sdl\GL_GetProcAddress(input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4759)

  Source: [SDL_video.h:3105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3105) · [SDL_video.h:3158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3c4f5754bc13823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_GL_GetProcAddress) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15849)

  Get the swap interval for the current OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15849):**

  ```lm2
  ui\window\sdl\GL_GetSwapInterval(input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5602)

  Source: [SDL_video.h:3432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3432) · [SDL_video.h:3451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3451)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b1d698fc2d70a54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_GetSwapInterval) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15420)

  Get the name of the currently initialized video driver.

  **Result:** the name of the current video driver or NULL if no driver has been
  initialized.

  **Call shape [`SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15420):**

  ```lm2
  ui\window\sdl\GetCurrentVideoDriver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-760)

  Source: [SDL_video.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L587) · [SDL_video.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36829273fa2d2295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentVideoDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15430)

  Get the number of video drivers compiled into SDL.

  **Result:** the number of built in video drivers.

  **Call shape [`SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15430):**

  ```lm2
  ui\window\sdl\GetNumVideoDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-577)

  Source: [SDL_video.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L552) · [SDL_video.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5fc7f2d9f847bd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumVideoDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumVideoDrivers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14672)

  Get the name of a built in video driver.

  **Result:** the name of the video driver with the given **index**, or NULL if
  index is out of bounds.

  **Call shape [`SDL_GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14672):**

  ```lm2
  ui\window\sdl\GetVideoDriver(input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-605)

  Source: [SDL_video.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L565) · [SDL_video.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84f28b5566501b4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetVideoDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14587)

  Get a window from a stored ID.

  **Result:** the window associated with `id` or NULL if it doesn't exist; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14587):**

  ```lm2
  ui\window\sdl\GetWindowFromID(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2889)

  Source: [SDL_video.h:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1468) · [SDL_video.h:1484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1484)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d24cf13e5e7c14b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFromID](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15358)

  Get the raw ICC profile data for the screen the window is currently on.

  **Result:** the raw ICC profile data on success or NULL on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15358):**

  ```lm2
  ui\window\sdl\GetWindowICCProfile(input_window input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2187)

  Source: [SDL_video.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1052) · [SDL_video.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_877ea54c41c6826c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowICCProfile](https://wiki.libsdl.org/SDL3/SDL_GetWindowICCProfile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15603)

  Get the numeric ID of a window.

  **Result:** the ID of the window on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15603):**

  ```lm2
  ui\window\sdl\GetWindowID(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2882)

  Source: [SDL_video.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1450) · [SDL_video.h:1466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1466)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b663f1d6ea172c94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowID](https://wiki.libsdl.org/SDL3/SDL_GetWindowID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15776)

  Get the mouse confinement rectangle of a window.

  **Result:** a pointer to the mouse confinement rectangle of a window, or NULL
  if there isn't one.

  **Call shape [`SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15776):**

  ```lm2
  ui\window\sdl\GetWindowMouseRect(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4123)

  Source: [SDL_video.h:2669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2669) · [SDL_video.h:2684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2684)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02f0415607aac07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMouseRect](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L15159)

  Get the safe area for this window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L15159):**

  ```lm2
  ui\window\sdl\GetWindowSafeArea(input_window input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4364)

  Source: [SDL_video.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1876) · [SDL_video.h:1896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1896)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6348dcd7e8ad8df5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSafeArea](https://wiki.libsdl.org/SDL3/SDL_GetWindowSafeArea) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15836)

  Get a list of valid windows.

  **Result:** a NULL terminated array of SDL_Window pointers or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15836):**

  ```lm2
  ui\window\sdl\GetWindows(input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2243)

  Source: [SDL_video.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1081) · [SDL_video.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_501185f51fde4e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindows](https://wiki.libsdl.org/SDL3/SDL_GetWindows) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | Window is the target for buffer swapping, synchronization or notification. MakeCurrent binds it to the supplied OpenGL context. |
| `operation` | SDL_FlashOperation selects how to draw attention to the window. |
| `extension`, `path` | Extension is the OpenGL extension name to test; path is the library to load, with NULL selecting the system default. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14823)

  Request a window to demand attention from the user.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14823):**

  ```lm2
  ui\window\sdl\FlashWindow(input_window input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4176)

  Source: [SDL_video.h:2928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2928) · [SDL_video.h:2940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2940)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12e29b306a54150f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlashWindow](https://wiki.libsdl.org/SDL3/SDL_FlashWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14629)

  Check if an OpenGL extension is supported for the current context.

  **Result:** true if the extension is supported, false otherwise.

  **Call shape [`SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14629):**

  ```lm2
  ui\window\sdl\GL_ExtensionSupported(input_extension)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4835)

  Source: [SDL_video.h:3190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3190) · [SDL_video.h:3211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_becfacc3e4b47719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_ExtensionSupported](https://wiki.libsdl.org/SDL3/SDL_GL_ExtensionSupported) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14640)

  Dynamically load an OpenGL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14640):**

  ```lm2
  ui\window\sdl\GL_LoadLibrary(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4731)

  Source: [SDL_video.h:3081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3081) · [SDL_video.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bee34dcccf7ecdf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_LoadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14837)

  Set up an OpenGL context for rendering into an OpenGL window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14837):**

  ```lm2
  ui\window\sdl\GL_MakeCurrent(input_window input_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5478)

  Source: [SDL_video.h:3296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3296) · [SDL_video.h:3312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3312)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a0e855ab20ac364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_MakeCurrent](https://wiki.libsdl.org/SDL3/SDL_GL_MakeCurrent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15666)

  Update a window with OpenGL rendering.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15666):**

  ```lm2
  ui\window\sdl\GL_SwapWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5621)

  Source: [SDL_video.h:3453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3453) · [SDL_video.h:3471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a39e7e961937190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SwapWindow](https://wiki.libsdl.org/SDL3/SDL_GL_SwapWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15729)

  Block until any pending window state is finalized.

  **Result:** true on success or false if the operation timed out before the
  window was in the requested state.

  **Call shape [`SDL_SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15729):**

  ```lm2
  ui\window\sdl\SyncWindow(input_window)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_video.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3595)

  Source: [SDL_video.h:2362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2362) · [SDL_video.h:2391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L2391)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea0c17ac0015abe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SyncWindow](https://wiki.libsdl.org/SDL3/SDL_SyncWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Resets attributes for newly created OpenGL contexts to their defaults.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15480)

  Reset all previously set OpenGL context attributes to their default values.

  **Call shape [`SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15480):**

  ```lm2
  ui\window\sdl\GL_ResetAttributes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4965)

  Source: [SDL_video.h:3213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3213) · [SDL_video.h:3223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3223)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c571ba5a39a02311).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_ResetAttributes](https://wiki.libsdl.org/SDL3/SDL_GL_ResetAttributes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Releases the OpenGL library loaded by SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15486)

  Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().

  **Call shape [`SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15486):**

  ```lm2
  ui\window\sdl\GL_UnloadLibrary()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_video.c:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4804)

  Source: [SDL_video.h:3179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3179) · [SDL_video.h:3188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_video.h#L3188)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55c7e2612ae9e3ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_UnloadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
