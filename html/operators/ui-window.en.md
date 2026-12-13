# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\window`.

Create a window with dimensions and properties, then service events and update its state in response to the user. Position, visibility and display mode are separate settings; destroying the window ends the resource lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L14116) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L14902)

  Create a child popup window of the specified parent window.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L14902):**

  ```lm2
  ui\window\sdl\CreatePopupWindow(input_parent input_offset_x input_offset_y input_w input_h input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The window size is a request and may be different than expected based on
  the desktop layout and window manager policies. Your application should be
  prepared to handle a window of any size.

  The flags parameter **must** contain at least one of the following:

  - `SDL_WINDOW_TOOLTIP`: The popup window is a tooltip and will not pass any
  input events.
  - `SDL_WINDOW_POPUP_MENU`: The popup window is a popup menu. The topmost
  popup menu will implicitly gain the keyboard focus.

  The following flags are not relevant to popup window creation and will be
  ignored:

  - `SDL_WINDOW_MINIMIZED`
  - `SDL_WINDOW_MAXIMIZED`
  - `SDL_WINDOW_FULLSCREEN`
  - `SDL_WINDOW_BORDERLESS`

  The following flags are incompatible with popup window creation and will
  cause it to fail:

  - `SDL_WINDOW_UTILITY`
  - `SDL_WINDOW_MODAL`

  The parent parameter **must** be non-null and a valid window. The parent of
  a popup window can be either a regular, toplevel window, or another popup
  window.

  Popup windows cannot be minimized, maximized, made fullscreen, raised,
  flash, be made a modal window, be the parent of a toplevel window, or grab
  the mouse and/or keyboard. Attempts to do so will fail.

  Popup windows implicitly do not have a border/decorations and do not appear
  on the taskbar/dock or in lists of windows such as alt-tab menus.

  By default, popup window positions will automatically be constrained to
  keep the entire window within display bounds. This can be overridden with
  the `SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN` property.

  By default, popup menus will automatically grab keyboard focus from the
  parent when shown. This behavior can be overridden by setting the
  `SDL_WINDOW_NOT_FOCUSABLE` flag, setting the
  `SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN` property to false, or toggling
  it after creation via the `SDL_SetWindowFocusable()` function.

  If a parent window is hidden or destroyed, any child popup windows will be
  recursively hidden or destroyed as well. Child popup windows not explicitly
  hidden will be restored when the parent is shown.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateWindow
  sa: SDL_CreateWindowWithProperties
  sa: SDL_DestroyWindow
  sa: SDL_GetWindowParent

  </details>

  **C implementation:** [SDL_video.c:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2631)

  Source: [SDL_video.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1186) · [LMX adapter: ui.lm2:14887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14887) · [SDL_video.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1260) · [LMX adapter: ui.lm2:14887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14887)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b4a398f50981b274).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreatePopupWindow](https://wiki.libsdl.org/SDL3/SDL_CreatePopupWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14687)

  Create a window with the specified dimensions and flags.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L14687):**

  ```lm2
  ui\window\sdl\CreateWindow(input_title input_w input_h input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The window size is a request and may be different than expected based on
  the desktop layout and window manager policies. Your application should be
  prepared to handle a window of any size.

  `flags` may be any of the following OR'd together:

  - `SDL_WINDOW_FULLSCREEN`: fullscreen window at desktop resolution
  - `SDL_WINDOW_OPENGL`: window usable with an OpenGL context
  - `SDL_WINDOW_HIDDEN`: window is not visible
  - `SDL_WINDOW_BORDERLESS`: no window decoration
  - `SDL_WINDOW_RESIZABLE`: window can be resized
  - `SDL_WINDOW_MINIMIZED`: window is minimized
  - `SDL_WINDOW_MAXIMIZED`: window is maximized
  - `SDL_WINDOW_MOUSE_GRABBED`: window has grabbed mouse focus
  - `SDL_WINDOW_INPUT_FOCUS`: window has input focus
  - `SDL_WINDOW_MOUSE_FOCUS`: window has mouse focus
  - `SDL_WINDOW_EXTERNAL`: window not created by SDL
  - `SDL_WINDOW_MODAL`: window is modal
  - `SDL_WINDOW_HIGH_PIXEL_DENSITY`: window uses high pixel density back
  buffer if possible
  - `SDL_WINDOW_MOUSE_CAPTURE`: window has mouse captured (unrelated to
  MOUSE_GRABBED)
  - `SDL_WINDOW_ALWAYS_ON_TOP`: window should always be above others
  - `SDL_WINDOW_UTILITY`: window should be treated as a utility window, not
  showing in the task bar and window list
  - `SDL_WINDOW_TOOLTIP`: window should be treated as a tooltip and does not
  get mouse or keyboard focus, requires a parent window
  - `SDL_WINDOW_POPUP_MENU`: window should be treated as a popup menu,
  requires a parent window
  - `SDL_WINDOW_KEYBOARD_GRABBED`: window has grabbed keyboard input
  - `SDL_WINDOW_VULKAN`: window usable with a Vulkan instance
  - `SDL_WINDOW_METAL`: window usable with a Metal instance
  - `SDL_WINDOW_TRANSPARENT`: window with transparent buffer
  - `SDL_WINDOW_NOT_FOCUSABLE`: window should not be focusable

  The SDL_Window will be shown if SDL_WINDOW_HIDDEN is not set. If hidden at
  creation time, SDL_ShowWindow() can be used to show it later.

  On Apple's macOS, you **must** set the NSHighResolutionCapable Info.plist
  property to YES, otherwise you will not receive a High-DPI OpenGL canvas.

  The window pixel size may differ from its window coordinate size if the
  window is on a high pixel density display. Use SDL_GetWindowSize() to query
  the client area's size in window coordinates, and
  SDL_GetWindowSizeInPixels() or SDL_GetRenderOutputSize() to query the
  drawable size in pixels. Note that the drawable size can vary after the
  window is created and should be queried again if you get an
  SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED event.

  If the window is created with any of the SDL_WINDOW_OPENGL or
  SDL_WINDOW_VULKAN flags, then the corresponding LoadLibrary function
  (SDL_GL_LoadLibrary or SDL_Vulkan_LoadLibrary) is called and the
  corresponding UnloadLibrary function is called by SDL_DestroyWindow().

  If SDL_WINDOW_VULKAN is specified and there isn't a working Vulkan driver,
  SDL_CreateWindow() will fail, because SDL_Vulkan_LoadLibrary() will fail.

  If SDL_WINDOW_METAL is specified on an OS that does not support Metal,
  SDL_CreateWindow() will fail.

  If you intend to use this window with an SDL_Renderer, you should use
  SDL_CreateWindowAndRenderer() instead of this function, to avoid window
  flicker.

  On non-Apple devices, SDL requires you to either not link to the Vulkan
  loader or link to a dynamic library version. This limitation may be removed
  in a future version of SDL.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateWindowAndRenderer
  sa: SDL_CreatePopupWindow
  sa: SDL_CreateWindowWithProperties
  sa: SDL_DestroyWindow

  </details>

  **C implementation:** [SDL_video.c:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2616)

  Source: [SDL_video.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1097) · [LMX adapter: ui.lm2:14675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14675) · [SDL_video.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1184) · [LMX adapter: ui.lm2:14675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14675)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_023dfde9080721a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateWindow](https://wiki.libsdl.org/SDL3/SDL_CreateWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14414)

  Create a window with the specified properties.

  **Result:** the window that was created or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L14414):**

  ```lm2
  ui\window\sdl\CreateWindowWithProperties(input_props)
  ```

  <a id="worked-capi_de01ce8c18a99101"></a>
  **LMX example · `SDL_CreateWindowWithProperties`**

  Save the address returned by `CreateWindowWithProperties` and check it before accessing the data.

  ```lm2
  @ui\window\sdl\SDL_Window: address := ui\window\sdl\CreateWindowWithProperties(props)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The window size is a request and may be different than expected based on
  the desktop layout and window manager policies. Your application should be
  prepared to handle a window of any size.

  These are the supported properties:

  - `SDL_PROP_WINDOW_CREATE_ALWAYS_ON_TOP_BOOLEAN`: true if the window should
  be always on top
  - `SDL_PROP_WINDOW_CREATE_BORDERLESS_BOOLEAN`: true if the window has no
  window decoration
  - `SDL_PROP_WINDOW_CREATE_CONSTRAIN_POPUP_BOOLEAN`: true if the "tooltip"
  and "menu" window types should be automatically constrained to be
  entirely within display bounds (default), false if no constraints on the
  position are desired.
  - `SDL_PROP_WINDOW_CREATE_EXTERNAL_GRAPHICS_CONTEXT_BOOLEAN`: true if the
  window will be used with an externally managed graphics context.
  - `SDL_PROP_WINDOW_CREATE_FOCUSABLE_BOOLEAN`: true if the window should
  accept keyboard input (defaults true)
  - `SDL_PROP_WINDOW_CREATE_FULLSCREEN_BOOLEAN`: true if the window should
  start in fullscreen mode at desktop resolution
  - `SDL_PROP_WINDOW_CREATE_HEIGHT_NUMBER`: the height of the window
  - `SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN`: true if the window should start
  hidden
  - `SDL_PROP_WINDOW_CREATE_HIGH_PIXEL_DENSITY_BOOLEAN`: true if the window
  uses a high pixel density buffer if possible
  - `SDL_PROP_WINDOW_CREATE_MAXIMIZED_BOOLEAN`: true if the window should
  start maximized
  - `SDL_PROP_WINDOW_CREATE_MENU_BOOLEAN`: true if the window is a popup menu
  - `SDL_PROP_WINDOW_CREATE_METAL_BOOLEAN`: true if the window will be used
  with Metal rendering
  - `SDL_PROP_WINDOW_CREATE_MINIMIZED_BOOLEAN`: true if the window should
  start minimized
  - `SDL_PROP_WINDOW_CREATE_MODAL_BOOLEAN`: true if the window is modal to
  its parent
  - `SDL_PROP_WINDOW_CREATE_MOUSE_GRABBED_BOOLEAN`: true if the window starts
  with grabbed mouse focus
  - `SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN`: true if the window will be used
  with OpenGL rendering
  - `SDL_PROP_WINDOW_CREATE_PARENT_POINTER`: an SDL_Window that will be the
  parent of this window, required for windows with the "tooltip", "menu",
  and "modal" properties
  - `SDL_PROP_WINDOW_CREATE_RESIZABLE_BOOLEAN`: true if the window should be
  resizable
  - `SDL_PROP_WINDOW_CREATE_TITLE_STRING`: the title of the window, in UTF-8
  encoding
  - `SDL_PROP_WINDOW_CREATE_TRANSPARENT_BOOLEAN`: true if the window show
  transparent in the areas with alpha of 0
  - `SDL_PROP_WINDOW_CREATE_TOOLTIP_BOOLEAN`: true if the window is a tooltip
  - `SDL_PROP_WINDOW_CREATE_UTILITY_BOOLEAN`: true if the window is a utility
  window, not showing in the task bar and window list
  - `SDL_PROP_WINDOW_CREATE_VULKAN_BOOLEAN`: true if the window will be used
  with Vulkan rendering
  - `SDL_PROP_WINDOW_CREATE_WIDTH_NUMBER`: the width of the window
  - `SDL_PROP_WINDOW_CREATE_X_NUMBER`: the x position of the window, or
  `SDL_WINDOWPOS_CENTERED`, defaults to `SDL_WINDOWPOS_UNDEFINED`. This is
  relative to the parent for windows with the "tooltip" or "menu" property
  set.
  - `SDL_PROP_WINDOW_CREATE_Y_NUMBER`: the y position of the window, or
  `SDL_WINDOWPOS_CENTERED`, defaults to `SDL_WINDOWPOS_UNDEFINED`. This is
  relative to the parent for windows with the "tooltip" or "menu" property
  set.

  These are additional supported properties on macOS:

  - `SDL_PROP_WINDOW_CREATE_COCOA_WINDOW_POINTER`: the
  `(__unsafe_unretained)` NSWindow associated with the window, if you want
  to wrap an existing window.
  - `SDL_PROP_WINDOW_CREATE_COCOA_VIEW_POINTER`: the `(__unsafe_unretained)`
  NSView associated with the window, defaults to `[window contentView]`

  These are additional supported properties on iOS, tvOS, and visionOS:

  - `SDL_PROP_WINDOW_CREATE_WINDOWSCENE_POINTER`: the `(__unsafe_unretained)`
  UIWindowScene associated with the window, defaults to the active window
  scene.

  These are additional supported properties on Wayland:

  - `SDL_PROP_WINDOW_CREATE_WAYLAND_SURFACE_ROLE_CUSTOM_BOOLEAN` - true if
  the application wants to use the Wayland surface for a custom role and
  does not want it attached to an XDG toplevel window. See
  [README-wayland](README-wayland) for more information on using custom
  surfaces.
  - `SDL_PROP_WINDOW_CREATE_WAYLAND_CREATE_EGL_WINDOW_BOOLEAN` - true if the
  application wants an associated `wl_egl_window` object to be created and
  attached to the window, even if the window does not have the OpenGL
  property or `SDL_WINDOW_OPENGL` flag set.
  - `SDL_PROP_WINDOW_CREATE_WAYLAND_WL_SURFACE_POINTER` - the wl_surface
  associated with the window, if you want to wrap an existing window. See
  [README-wayland](README-wayland) for more information.

  These are additional supported properties on Windows:

  - `SDL_PROP_WINDOW_CREATE_WIN32_HWND_POINTER`: the HWND associated with the
  window, if you want to wrap an existing window.
  - `SDL_PROP_WINDOW_CREATE_WIN32_PIXEL_FORMAT_HWND_POINTER`: optional,
  another window to share pixel format with, useful for OpenGL windows

  These are additional supported properties with X11:

  - `SDL_PROP_WINDOW_CREATE_X11_WINDOW_NUMBER`: the X11 Window associated
  with the window, if you want to wrap an existing window.

  The window is implicitly shown if the "hidden" property is not set.

  These are additional supported properties with Emscripten:

  - `SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_CANVAS_ID_STRING`: the id given to the
  canvas element. This should start with a '#' sign
  - `SDL_PROP_WINDOW_CREATE_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING`: override the
  binding element for keyboard inputs for this canvas. The variable can be
  one of:
  - "#window": the javascript window object (default)
  - "#document": the javascript document object
  - "#screen": the javascript window.screen object
  - "#canvas": the WebGL canvas element
  - "#none": Don't bind anything at all
  - any other string without a leading # sign applies to the element on the
  page with that ID. Windows with the "tooltip" and "menu" properties are
  popup windows and have the behaviors and guidelines outlined in
  SDL_CreatePopupWindow().

  If this window is being created to be used with an SDL_Renderer, you should
  not add a graphics API specific property
  (`SDL_PROP_WINDOW_CREATE_OPENGL_BOOLEAN`, etc), as SDL will handle that
  internally when it chooses a renderer. However, SDL might need to recreate
  your window at that point, which may cause the window to appear briefly,
  and then flicker as it is recreated. The correct approach to this is to
  create the window with the `SDL_PROP_WINDOW_CREATE_HIDDEN_BOOLEAN` property
  set to true, then create the renderer, then show the window with
  SDL_ShowWindow().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateProperties
  sa: SDL_CreateWindow
  sa: SDL_DestroyWindow

  </details>

  **C implementation:** [SDL_video.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2390)

  Source: [SDL_video.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1262) · [LMX adapter: ui.lm2:14407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14407) · [SDL_video.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1409) · [LMX adapter: ui.lm2:14407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14407)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_de01ce8c18a99101).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateWindowWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateWindowWithProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15409)

  Create an OpenGL context for an OpenGL window, and make it current.

  **Result:** the OpenGL context associated with `window` or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L15409):**

  ```lm2
  ui\window\sdl\GL_CreateContext(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The OpenGL context will be created with the current states set through
  SDL_GL_SetAttribute().

  The SDL_Window specified must have been created with the SDL_WINDOW_OPENGL
  flag, or context creation will fail.

  Windows users new to OpenGL should note that, for historical reasons, GL
  functions added after OpenGL version 1.1 are not available by default.
  Those functions must be loaded at run-time, either with an OpenGL
  extension-handling library or with SDL_GL_GetProcAddress() and its related
  functions.

  SDL_GLContext is opaque to the application.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_DestroyContext
  sa: SDL_GL_MakeCurrent

  </details>

  **C implementation:** [SDL_video.c:5425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5425)

  Source: [SDL_video.h:3266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3266) · [LMX adapter: ui.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15401) · [SDL_video.h:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3294) · [LMX adapter: ui.lm2:15401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8d535af6b551188c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_CreateContext](https://wiki.libsdl.org/SDL3/SDL_GL_CreateContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | The window, its surface or the OpenGL context released by the corresponding Destroy function. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | The nearest-fullscreen-mode query takes a display, dimensions and refresh rate in hertz. The flag includes high-density modes; closest receives the found mode. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15648)

  Destroy a window.

  **Call shape [`SDL_DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L15648):**

  ```lm2
  ui\window\sdl\DestroyWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any child windows owned by the window will be recursively destroyed as
  well.

  Note that on some platforms, the visible window may not actually be removed
  from the screen until the SDL event loop is pumped again, even though the
  SDL_Window is no longer valid after this call.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreatePopupWindow
  sa: SDL_CreateWindow
  sa: SDL_CreateWindowWithProperties

  </details>

  **C implementation:** [SDL_video.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4518)

  Source: [SDL_video.h:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2998) · [LMX adapter: ui.lm2:15643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15643) · [SDL_video.h:3018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3018) · [LMX adapter: ui.lm2:15643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ff413660a8ba1d71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyWindow](https://wiki.libsdl.org/SDL3/SDL_DestroyWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15522)

  Destroy the surface associated with the window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15522):**

  ```lm2
  ui\window\sdl\DestroyWindowSurface(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSurface
  sa: SDL_WindowHasSurface

  </details>

  **C implementation:** [SDL_video.c:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3777)

  Source: [SDL_video.h:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2533) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2547) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e7403f779159b36).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DestroyWindowSurface](https://wiki.libsdl.org/SDL3/SDL_DestroyWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14342)

  Delete an OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L14342):**

  ```lm2
  ui\window\sdl\GL_DestroyContext(input_context)
  ```

  <a id="worked-capi_841dc1780a6cd5c1"></a>
  **LMX example · `SDL_GL_DestroyContext`**

  Record the answer from `GL_DestroyContext` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_DestroyContext(context)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_CreateContext

  </details>

  **C implementation:** [SDL_video.c:5636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5636)

  Source: [SDL_video.h:3473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3473) · [LMX adapter: ui.lm2:14335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14335) · [SDL_video.h:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3486) · [LMX adapter: ui.lm2:14335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14335)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_841dc1780a6cd5c1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_DestroyContext](https://wiki.libsdl.org/SDL3/SDL_GL_DestroyContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14587)

  Get the closest match to the requested display mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14587):**

  ```lm2
  ui\window\sdl\GetClosestFullscreenDisplayMode(input_displayID input_w input_h input_refresh_rate input_include_high_density_modes input_closest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The available display modes are scanned and `closest` is filled in with the
  closest mode matching the requested mode and returned. The mode format and
  refresh rate default to the desktop mode if they are set to 0. The modes
  are scanned with size being first priority, format being second priority,
  and finally checking the refresh rate. If all the available modes are too
  small, then false is returned.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays
  sa: SDL_GetFullscreenDisplayModes

  </details>

  **C implementation:** [SDL_video.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1373)

  Source: [SDL_video.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-835) · [LMX adapter: ui.lm2:14570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14570) · [SDL_video.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-864) · [LMX adapter: ui.lm2:14570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f060c7c63ad7d668).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetClosestFullscreenDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetClosestFullscreenDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

Window selects the window for a keyboard/mouse-grab or parent query. GetGrabbedWindow takes no arguments and returns the grabbed window.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15336)

  Get the window that currently has an input grab enabled.

  **Result:** the window if input is grabbed or NULL otherwise.

  **Call shape [`SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L15336):**

  ```lm2
  ui\window\sdl\GetGrabbedWindow()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowMouseGrab
  sa: SDL_SetWindowKeyboardGrab

  </details>

  **C implementation:** [SDL_video.c:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4092)

  Source: [SDL_video.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2633) · [LMX adapter: ui.lm2:15321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15321) · [SDL_video.h:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2645) · [LMX adapter: ui.lm2:15321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b5eaa71ae5abe42).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetGrabbedWindow](https://wiki.libsdl.org/SDL3/SDL_GetGrabbedWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15536)

  Get a window's keyboard grab mode.

  **Result:** true if keyboard is grabbed, and false otherwise.

  **Call shape [`SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L15536):**

  ```lm2
  ui\window\sdl\GetWindowKeyboardGrab(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowKeyboardGrab

  </details>

  **C implementation:** [SDL_video.c:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4080)

  Source: [SDL_video.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2602) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2614) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3e246742a18fbcf4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowKeyboardGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15543)

  Get a window's mouse grab mode.

  **Result:** true if mouse is grabbed, and false otherwise.

  **Call shape [`SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L15543):**

  ```lm2
  ui\window\sdl\GetWindowMouseGrab(input_window)
  ```

  <a id="worked-capi_337f2c18ea84971a"></a>
  **LMX example · `SDL_GetWindowMouseGrab`**

  Record the answer from `GetWindowMouseGrab` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetWindowMouseGrab(window)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  sa: SDL_SetWindowMouseRect
  sa: SDL_SetWindowMouseGrab
  sa: SDL_SetWindowKeyboardGrab

  </details>

  **C implementation:** [SDL_video.c:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4086)

  Source: [SDL_video.h:2616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2616) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2631) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_337f2c18ea84971a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15362)

  Get parent of a window.

  **Result:** the parent of the window on success or NULL if the window has no
  parent.

  **Call shape [`SDL_GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15362):**

  ```lm2
  ui\window\sdl\GetWindowParent(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreatePopupWindow

  </details>

  **C implementation:** [SDL_video.c:2908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2908)

  Source: [SDL_video.h:1486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1486) · [LMX adapter: ui.lm2:15355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15355) · [SDL_video.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1499) · [LMX adapter: ui.lm2:15355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15355)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cca8153f89a9b5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowParent](https://wiki.libsdl.org/SDL3/SDL_GetWindowParent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to show, hide, minimize, maximize or raise. |
| `x`, `y` | The input system-menu position in window-client coordinates. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15550)

  Hide a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L15550):**

  ```lm2
  ui\window\sdl\HideWindow(input_window)
  ```

  <a id="worked-capi_42b9e9b998bc06d6"></a>
  **LMX example · `SDL_HideWindow`**

  Record the answer from `HideWindow` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\HideWindow(window)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ShowWindow
  sa: SDL_WINDOW_HIDDEN

  </details>

  **C implementation:** [SDL_video.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3451)

  Source: [SDL_video.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2201) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2215) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_42b9e9b998bc06d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_HideWindow](https://wiki.libsdl.org/SDL3/SDL_HideWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15557)

  Request that the window be made as large as possible.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15557):**

  ```lm2
  ui\window\sdl\MaximizeWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Non-resizable windows can't be maximized. The window must have the
  SDL_WINDOW_RESIZABLE flag set, or this will have no effect.

  On some windowing systems this request is asynchronous and the new window
  state may not have have been applied immediately upon the return of this
  function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window state changes, an SDL_EVENT_WINDOW_MAXIMIZED event will be
  emitted. Note that, as this is just a request, the windowing system can
  deny the state change.

  When maximizing a window, whether the constraints set via
  SDL_SetWindowMaximumSize() are honored depends on the policy of the window
  manager. Win32 and macOS enforce the constraints when maximizing, while X11
  and Wayland window managers may vary.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_MinimizeWindow
  sa: SDL_RestoreWindow
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:3499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3499)

  Source: [SDL_video.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2237) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2269) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1e9fe59da07f791d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MaximizeWindow](https://wiki.libsdl.org/SDL3/SDL_MaximizeWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15564)

  Request that the window be minimized to an iconic representation.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L15564):**

  ```lm2
  ui\window\sdl\MinimizeWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the window is in a fullscreen state, this request has no direct effect.
  It may alter the state the window is returned to when leaving fullscreen.

  On some windowing systems this request is asynchronous and the new window
  state may not have been applied immediately upon the return of this
  function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window state changes, an SDL_EVENT_WINDOW_MINIMIZED event will be
  emitted. Note that, as this is just a request, the windowing system can
  deny the state change.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_MaximizeWindow
  sa: SDL_RestoreWindow
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3522)

  Source: [SDL_video.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2271) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2298) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9718a8ab7633345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_MinimizeWindow](https://wiki.libsdl.org/SDL3/SDL_MinimizeWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15571)

  Request that a window be raised above other windows and gain the input focus.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L15571):**

  ```lm2
  ui\window\sdl\RaiseWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The result of this request is subject to desktop window manager policy,
  particularly if raising the requested window would result in stealing focus
  from another application. If the window is successfully raised and gains
  input focus, an SDL_EVENT_WINDOW_FOCUS_GAINED event will be emitted, and
  the window will have the SDL_WINDOW_INPUT_FOCUS flag set.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:3486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3486)

  Source: [SDL_video.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2217) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2235) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e38566175c5660fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RaiseWindow](https://wiki.libsdl.org/SDL3/SDL_RaiseWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15578)

  Request that the size and position of a minimized or maximized window be restored.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L15578):**

  ```lm2
  ui\window\sdl\RestoreWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the window is in a fullscreen state, this request has no direct effect.
  It may alter the state the window is returned to when leaving fullscreen.

  On some windowing systems this request is asynchronous and the new window
  state may not have have been applied immediately upon the return of this
  function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window state changes, an SDL_EVENT_WINDOW_RESTORED event will be
  emitted. Note that, as this is just a request, the windowing system can
  deny the state change.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_MaximizeWindow
  sa: SDL_MinimizeWindow
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3541)

  Source: [SDL_video.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2300) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2328) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d09e807a252ac5c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RestoreWindow](https://wiki.libsdl.org/SDL3/SDL_RestoreWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15585)

  Show a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L15585):**

  ```lm2
  ui\window\sdl\ShowWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_HideWindow
  sa: SDL_RaiseWindow

  </details>

  **C implementation:** [SDL_video.c:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3417)

  Source: [SDL_video.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2185) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2199) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f52ea02984bb1240).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowWindow](https://wiki.libsdl.org/SDL3/SDL_ShowWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L14882)

  Display the system-level window menu.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L14882):**

  ```lm2
  ui\window\sdl\ShowWindowSystemMenu(input_window input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This default window menu is provided by the system and on some platforms
  provides functionality for setting or changing privileged state on the
  window, such as moving it between workspaces or displays, or toggling the
  always-on-top property.

  On platforms or desktops where this is unsupported, this function does
  nothing.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6146)

  Source: [SDL_video.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2794) · [LMX adapter: ui.lm2:14863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14863) · [SDL_video.h:2817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2817) · [LMX adapter: ui.lm2:14863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4c67db06a54d9ca5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ShowWindowSystemMenu](https://wiki.libsdl.org/SDL3/SDL_ShowWindowSystemMenu) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to modify. |
| `focusable`, `grabbed`, `modal` | Enables focusability, input grabbing or window modality. |
| `parent` | The new parent window. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L14942)

  Set whether the window may have input focus.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L14942):**

  ```lm2
  ui\window\sdl\SetWindowFocusable(input_window input_focusable)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:3928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3928)

  Source: [SDL_video.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2779) · [LMX adapter: ui.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14933) · [SDL_video.h:2791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2791) · [LMX adapter: ui.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14933)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e6043d29c43f9a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFocusable](https://wiki.libsdl.org/SDL3/SDL_SetWindowFocusable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L14968)

  Set a window's keyboard grab mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L14968):**

  ```lm2
  ui\window\sdl\SetWindowKeyboardGrab(input_window input_grabbed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Keyboard grab enables capture of system keyboard shortcuts like Alt+Tab or
  the Meta/Super key. Note that not all system keyboard shortcuts can be
  captured by applications (one example is Ctrl+Alt+Del on Windows).

  This is primarily intended for specialized applications such as VNC clients
  or VM frontends. Normal games should not use keyboard grab.

  When keyboard grab is enabled, SDL will continue to handle Alt+Tab when the
  window is full-screen to ensure the user is not trapped in your
  application. If you have a custom keyboard shortcut to exit fullscreen
  mode, you may suppress this behavior with
  `SDL_HINT_ALLOW_ALT_TAB_WHILE_GRABBED`.

  If the caller enables a grab while another window is currently grabbed, the
  other window loses its grab in favor of the caller's window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowKeyboardGrab
  sa: SDL_SetWindowMouseGrab

  </details>

  **C implementation:** [SDL_video.c:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4020)

  Source: [SDL_video.h:2549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2549) · [LMX adapter: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14959) · [SDL_video.h:2580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2580) · [LMX adapter: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14959)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b7bc6ee5f30ebef7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowKeyboardGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowKeyboardGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L14989)

  Toggle the state of the window as modal.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L14989):**

  ```lm2
  ui\window\sdl\SetWindowModal(input_window input_modal)
  ```

  <a id="worked-capi_0d2e4dc0d4be9370"></a>
  **LMX example · `SDL_SetWindowModal`**

  Record the answer from `SetWindowModal` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowModal(window modal)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  To enable modal status on a window, the window must currently be the child
  window of a parent, or toggling modal status on will fail.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowParent
  sa: SDL_WINDOW_MODAL

  </details>

  **C implementation:** [SDL_video.c:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3859)

  Source: [SDL_video.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2759) · [LMX adapter: ui.lm2:14980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14980) · [SDL_video.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2777) · [LMX adapter: ui.lm2:14980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14980)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d2e4dc0d4be9370).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowModal](https://wiki.libsdl.org/SDL3/SDL_SetWindowModal) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L14976)

  Set a window's mouse grab mode.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L14976):**

  ```lm2
  ui\window\sdl\SetWindowMouseGrab(input_window input_grabbed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Mouse grab confines the mouse cursor to the window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  sa: SDL_SetWindowMouseRect
  sa: SDL_SetWindowKeyboardGrab

  </details>

  **C implementation:** [SDL_video.c:4050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4050)

  Source: [SDL_video.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2582) · [LMX adapter: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14959) · [SDL_video.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2600) · [LMX adapter: ui.lm2:14959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14959)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_69342061965229f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMouseGrab](https://wiki.libsdl.org/SDL3/SDL_SetWindowMouseGrab) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15374)

  Set the window as a child of a parent window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L15374):**

  ```lm2
  ui\window\sdl\SetWindowParent(input_window input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the window is already the child of an existing window, it will be
  reparented to the new owner. Setting the parent window to NULL unparents
  the window and removes child window status.

  If a parent window is hidden or destroyed, the operation will be
  recursively applied to child windows. Child windows hidden with the parent
  that did not have their hidden status explicitly set will be restored when
  the parent is shown.

  Attempting to set the parent of a window that is currently in the modal
  state will fail. Use SDL_SetWindowModal() to cancel the modal status before
  attempting to change the parent.

  Popup windows cannot change parents and attempts to do so will fail.

  Setting a parent window that is currently the sibling or descendent of the
  child window results in undefined behavior.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowModal

  </details>

  **C implementation:** [SDL_video.c:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3827)

  Source: [SDL_video.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2725) · [LMX adapter: ui.lm2:15366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15366) · [SDL_video.h:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2757) · [LMX adapter: ui.lm2:15366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15366)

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

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15254)

  Get the currently active EGL display.

  **Result:** the currently active EGL display or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15254):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentDisplay()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5532)

  Source: [SDL_video.h:3340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3340) · [LMX adapter: ui.lm2:15247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15247) · [SDL_video.h:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3350) · [LMX adapter: ui.lm2:15247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_72faf260f4486b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetCurrentDisplay](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentDisplay) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14191)

  Get information about the current display mode.

  **Result:** a pointer to the desktop display mode or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14191):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayMode(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There's a difference between this function and SDL_GetDesktopDisplayMode()
  when SDL runs fullscreen and has changed the resolution. In that case this
  function will return the current display mode, and not the previous native
  display mode.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDesktopDisplayMode
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1506)

  Source: [SDL_video.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-887) · [LMX adapter: ui.lm2:14184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14184) · [SDL_video.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-906) · [LMX adapter: ui.lm2:14184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e8b9fbc9d4969798).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14139)

  Get the orientation of a display.

  **Result:** the SDL_DisplayOrientation enum value of the display, or
  `SDL_ORIENTATION_UNKNOWN` if it isn't available.

  **Call shape [`SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14139):**

  ```lm2
  ui\window\sdl\GetCurrentDisplayOrientation(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1137)

  Source: [SDL_video.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-765) · [LMX adapter: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14131) · [SDL_video.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-778) · [LMX adapter: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06e9a7ceab845cc1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDisplayOrientation) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14198)

  Get information about the desktop's display mode.

  **Result:** a pointer to the desktop display mode or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L14198):**

  ```lm2
  ui\window\sdl\GetDesktopDisplayMode(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There's a difference between this function and SDL_GetCurrentDisplayMode()
  when SDL runs fullscreen and has changed the resolution. In that case this
  function will return the previous native display mode, and not the current
  display mode.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetCurrentDisplayMode
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1480)

  Source: [SDL_video.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-866) · [LMX adapter: ui.lm2:14184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14184) · [SDL_video.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-885) · [LMX adapter: ui.lm2:14184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c700ef21b03addd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDesktopDisplayMode](https://wiki.libsdl.org/SDL3/SDL_GetDesktopDisplayMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14601)

  Get the desktop area represented by a display.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L14601):**

  ```lm2
  ui\window\sdl\GetDisplayBounds(input_displayID input_rect)
  ```

  <a id="worked-capi_1b8672daaaf9e86b"></a>
  **LMX example · `SDL_GetDisplayBounds`**

  Record the answer from `GetDisplayBounds` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetDisplayBounds(displayID rect)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  The primary display is often located at (0,0), but may be placed at a
  different location depending on monitor layout.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplayUsableBounds
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1062)

  Source: [SDL_video.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-704) · [LMX adapter: ui.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14592) · [SDL_video.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-722) · [LMX adapter: ui.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1b8672daaaf9e86b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayBounds) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14180)

  Get the content scale of a display.

  **Result:** the content scale of the display, or 0.0f on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L14180):**

  ```lm2
  ui\window\sdl\GetDisplayContentScale(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The content scale is the expected scale for content based on the DPI
  settings of the display. For example, a 4K display might have a 2.0 (200%)
  display scale, which means that the user expects UI elements to be twice as
  big on this display, to aid in readability.

  After window creation, SDL_GetWindowDisplayScale() should be used to query
  the content scale factor for individual windows instead of querying the
  display for a window and calling this function, as the per-window content
  scale factor may differ from the base value of the display it is on,
  particularly on high-DPI and/or multi-monitor desktop configurations.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowDisplayScale
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1168)

  Source: [SDL_video.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-780) · [LMX adapter: ui.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14173) · [SDL_video.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-805) · [LMX adapter: ui.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_30355be41360f7d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayContentScale](https://wiki.libsdl.org/SDL3/SDL_GetDisplayContentScale) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15661)

  Get the display containing a point.

  **Result:** the instance ID of the display containing the point or 0 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L15661):**

  ```lm2
  ui\window\sdl\GetDisplayForPoint(input_point)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1667)

  Source: [SDL_video.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-908) · [LMX adapter: ui.lm2:15653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15653) · [SDL_video.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-922) · [LMX adapter: ui.lm2:15653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15653)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8cdd8d01abcbd90c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForPoint](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForPoint) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15674)

  Get the display primarily containing a rect.

  **Result:** the instance ID of the display entirely containing the rect or
  closest to the center of the rect on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L15674):**

  ```lm2
  ui\window\sdl\GetDisplayForRect(input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1677)

  Source: [SDL_video.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-924) · [LMX adapter: ui.lm2:15666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15666) · [SDL_video.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-939) · [LMX adapter: ui.lm2:15666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b97440953db9e8dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForRect](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15386)

  Get the display associated with a window.

  **Result:** the instance ID of the display containing the center of the window
  on success or 0 on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L15386):**

  ```lm2
  ui\window\sdl\GetDisplayForWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1779)

  Source: [SDL_video.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-941) · [LMX adapter: ui.lm2:15378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15378) · [SDL_video.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-956) · [LMX adapter: ui.lm2:15378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d616e9acb36dbb47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayForWindow](https://wiki.libsdl.org/SDL3/SDL_GetDisplayForWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14169)

  Get the name of a display in UTF-8 encoding.

  **Result:** the name of a display or NULL on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L14169):**

  ```lm2
  ui\window\sdl\GetDisplayName(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1053)

  Source: [SDL_video.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-689) · [LMX adapter: ui.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14162) · [SDL_video.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-702) · [LMX adapter: ui.lm2:14162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a51d626bfb83376).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayName](https://wiki.libsdl.org/SDL3/SDL_GetDisplayName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14158)

  Get the properties associated with a display.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L14158):**

  ```lm2
  ui\window\sdl\GetDisplayProperties(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_DISPLAY_HDR_ENABLED_BOOLEAN`: true if the display has HDR
  headroom above the SDR white point. This is for informational and
  diagnostic purposes only, as not all platforms provide this information
  at the display level.

  On KMS/DRM:

  - `SDL_PROP_DISPLAY_KMSDRM_PANEL_ORIENTATION_NUMBER`: the "panel
  orientation" property for the display in degrees of clockwise rotation.
  Note that this is provided only as a hint, and the application is
  responsible for any coordinate transformations needed to conform to the
  requested display orientation.

  On Wayland:

  - `SDL_PROP_DISPLAY_WAYLAND_WL_OUTPUT_POINTER`: the wl_output associated
  with the display

  On Windows:

  - `SDL_PROP_DISPLAY_WINDOWS_HMONITOR_POINTER`: the monitor handle
  (HMONITOR) associated with the display

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1041)

  Source: [SDL_video.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-646) · [LMX adapter: ui.lm2:14151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14151) · [SDL_video.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-682) · [LMX adapter: ui.lm2:14151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8f6bd8ae3306c463).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayProperties](https://wiki.libsdl.org/SDL3/SDL_GetDisplayProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14609)

  Get the usable desktop area represented by a display, in screen coordinates.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L14609):**

  ```lm2
  ui\window\sdl\GetDisplayUsableBounds(input_displayID input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the same area as SDL_GetDisplayBounds() reports, but with portions
  reserved by the system removed. For example, on Apple's macOS, this
  subtracts the area occupied by the menu bar and dock.

  Setting a window to be fullscreen generally bypasses these unusable areas,
  so these are good guidelines for the maximum space available to a
  non-fullscreen window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplayBounds
  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1098)

  Source: [SDL_video.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-724) · [LMX adapter: ui.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14592) · [SDL_video.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-748) · [LMX adapter: ui.lm2:14592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f84fa401fe090958).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplayUsableBounds](https://wiki.libsdl.org/SDL3/SDL_GetDisplayUsableBounds) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15687)

  Get a list of currently connected displays.

  **Result:** a 0 terminated array of display instance IDs or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L15687):**

  ```lm2
  ui\window\sdl\GetDisplays(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-952)

  Source: [SDL_video.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-617) · [LMX adapter: ui.lm2:15679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15679) · [SDL_video.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-630) · [LMX adapter: ui.lm2:15679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15679)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c2a5ec93014679e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetDisplays](https://wiki.libsdl.org/SDL3/SDL_GetDisplays) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14624)

  Get a list of fullscreen display modes available on a display.

  **Result:** a NULL terminated array of display mode pointers or NULL on
  failure; call SDL_GetError() for more information. This is a
  single allocation that should be freed with SDL_free() when it is
  no longer needed.

  **Call shape [`SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L14624):**

  ```lm2
  ui\window\sdl\GetFullscreenDisplayModes(input_displayID input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The display modes are sorted in this priority:

  - w -> largest to smallest
  - h -> largest to smallest
  - bits per pixel -> more colors to fewer colors
  - packed pixel layout -> largest to smallest
  - refresh rate -> highest to lowest
  - pixel density -> lowest to highest

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1337)

  Source: [SDL_video.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-807) · [LMX adapter: ui.lm2:14614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14614) · [SDL_video.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-833) · [LMX adapter: ui.lm2:14614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14614)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_491e4f3223c407fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetFullscreenDisplayModes](https://wiki.libsdl.org/SDL3/SDL_GetFullscreenDisplayModes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14147)

  Get the orientation of a display when it is unrotated.

  **Result:** the SDL_DisplayOrientation enum value of the display, or
  `SDL_ORIENTATION_UNKNOWN` if it isn't available.

  **Call shape [`SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L14147):**

  ```lm2
  ui\window\sdl\GetNaturalDisplayOrientation(input_displayID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1123)

  Source: [SDL_video.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-750) · [LMX adapter: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14131) · [SDL_video.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-763) · [LMX adapter: ui.lm2:14131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14131)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a592e68b39b081f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNaturalDisplayOrientation](https://wiki.libsdl.org/SDL3/SDL_GetNaturalDisplayOrientation) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15234)

  Return the primary display.

  **Result:** the instance ID of the primary display on success or 0 on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L15234):**

  ```lm2
  ui\window\sdl\GetPrimaryDisplay()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetDisplays

  </details>

  **C implementation:** [SDL_video.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1000)

  Source: [SDL_video.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-632) · [LMX adapter: ui.lm2:15226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15226) · [SDL_video.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-644) · [LMX adapter: ui.lm2:15226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a746365da23e44b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrimaryDisplay](https://wiki.libsdl.org/SDL3/SDL_GetPrimaryDisplay) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15119)

  Get the aspect ratio of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L15119):**

  ```lm2
  ui\window\sdl\GetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowAspectRatio

  </details>

  **C implementation:** [SDL_video.c:3261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3261)

  Source: [SDL_video.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1939) · [LMX adapter: ui.lm2:15109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15109) · [SDL_video.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1956) · [LMX adapter: ui.lm2:15109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7db6c8d5bdb4fee9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_GetWindowAspectRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15207)

  Get the size of a window's borders (decorations) around the client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L15207):**

  ```lm2
  ui\window\sdl\GetWindowBordersSize(input_window input_top input_left input_bottom input_right)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note: If this function fails (returns false), the size values will be
  initialized to 0, 0, 0, 0 (if a non-NULL pointer is provided), as if the
  window in question was borderless.

  Note: This function may fail on systems where the window has not yet been
  decorated by the display server (for example, immediately after calling
  SDL_CreateWindow). It is recommended that you wait at least until the
  window has been presented and composited, so that the window system has a
  chance to decorate the window and provide the border dimensions to SDL.

  This function also returns false if getting the information is not
  supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSize

  </details>

  **C implementation:** [SDL_video.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3274)

  Source: [SDL_video.h:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1958) · [LMX adapter: ui.lm2:15195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15195) · [SDL_video.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1993) · [LMX adapter: ui.lm2:15195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15195)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_77717943efe3a5b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowBordersSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowBordersSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15488)

  Get the content display scale relative to a window's pixel size.

  **Result:** the display scale, or 0.0f on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L15488):**

  ```lm2
  ui\window\sdl\GetWindowDisplayScale(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a combination of the window pixel density and the display content
  scale, and is the expected scale for displaying content in this window. For
  example, if a 3840x2160 window had a display scale of 2.0, the user expects
  the content to take twice as many pixels and be the same physical size as
  if it were being displayed in a 1920x1080 window with a display scale of
  1.0.

  Conceptually this value corresponds to the scale display setting, and is
  updated when that setting is changed, or the window moves to a display with
  a different scale setting.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1888)

  Source: [SDL_video.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-977) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481) · [SDL_video.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-999) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ff2bc7f845bb541).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowDisplayScale](https://wiki.libsdl.org/SDL3/SDL_GetWindowDisplayScale) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15628)

  Query the display mode to use when a window is visible at fullscreen.

  **Result:** a pointer to the exclusive fullscreen mode to use or NULL for
  borderless fullscreen desktop mode.

  **Call shape [`SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15628):**

  ```lm2
  ui\window\sdl\GetWindowFullscreenMode(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowFullscreenMode
  sa: SDL_SetWindowFullscreen

  </details>

  **C implementation:** [SDL_video.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2175)

  Source: [SDL_video.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1036) · [LMX adapter: ui.lm2:15621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15621) · [SDL_video.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1050) · [LMX adapter: ui.lm2:15621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15621)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b12e3e45816fdc97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_GetWindowFullscreenMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15149)

  Get the maximum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L15149):**

  ```lm2
  ui\window\sdl\GetWindowMaximumSize(input_window input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMinimumSize
  sa: SDL_SetWindowMaximumSize

  </details>

  **C implementation:** [SDL_video.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3405)

  Source: [SDL_video.h:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2071) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139) · [SDL_video.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2089) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce42093aaeb7f826).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMaximumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15158)

  Get the minimum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L15158):**

  ```lm2
  ui\window\sdl\GetWindowMinimumSize(input_window input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMaximumSize
  sa: SDL_SetWindowMinimumSize

  </details>

  **C implementation:** [SDL_video.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3365)

  Source: [SDL_video.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2033) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139) · [SDL_video.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2051) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6904f77eef42e31e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowMinimumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15503)

  Get the pixel density of a window.

  **Result:** the pixel density or 0.0f on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L15503):**

  ```lm2
  ui\window\sdl\GetWindowPixelDensity(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a ratio of pixel size to window size. For example, if the window is
  1920x1080 and it has a high density back buffer of 3840x2160 pixels, it
  would have a pixel density of 2.0.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowDisplayScale

  </details>

  **C implementation:** [SDL_video.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-1874)

  Source: [SDL_video.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-958) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481) · [SDL_video.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-975) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_65e799da9737669e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPixelDensity](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelDensity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15421)

  Get the pixel format associated with the window.

  **Result:** the pixel format of the window on success or
  SDL_PIXELFORMAT_UNKNOWN on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L15421):**

  ```lm2
  ui\window\sdl\GetWindowPixelFormat(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2196)

  Source: [SDL_video.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1067) · [LMX adapter: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15413) · [SDL_video.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1079) · [LMX adapter: ui.lm2:15413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aba345eda646e2f8).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetWindowPixelFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15190)

  Get the position of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L15190):**

  ```lm2
  ui\window\sdl\GetWindowPosition(input_window input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the current position of the window as last reported by the
  windowing system.

  If you do not need the value for one of the positions a NULL may be passed
  in the `x` or `y` parameter.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowPosition

  </details>

  **C implementation:** [SDL_video.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3065)

  Source: [SDL_video.h:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1790) · [LMX adapter: ui.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15180) · [SDL_video.h:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1813) · [LMX adapter: ui.lm2:15180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15180)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d821793db4a89fb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_GetWindowPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15167)

  Get the size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L15167):**

  ```lm2
  ui\window\sdl\GetWindowSize(input_window input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The window pixel size may differ from its window coordinate size if the
  window is on a high pixel density display. Use SDL_GetWindowSizeInPixels()
  or SDL_GetRenderOutputSize() to get the real client area size in pixels.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetRenderOutputSize
  sa: SDL_GetWindowSizeInPixels
  sa: SDL_SetWindowSize
  sa: SDL_EVENT_WINDOW_RESIZED

  </details>

  **C implementation:** [SDL_video.c:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3232)

  Source: [SDL_video.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1852) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139) · [SDL_video.h:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1874) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e5fe9df4ba01957f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSize](https://wiki.libsdl.org/SDL3/SDL_GetWindowSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15176)

  Get the size of a window's client area, in pixels.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L15176):**

  ```lm2
  ui\window\sdl\GetWindowSizeInPixels(input_window input_w input_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateWindow
  sa: SDL_GetWindowSize

  </details>

  **C implementation:** [SDL_video.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3303)

  Source: [SDL_video.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1995) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139) · [SDL_video.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2013) · [LMX adapter: ui.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15139)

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

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14802)

  Request that the aspect ratio of a window's client area be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L14802):**

  ```lm2
  ui\window\sdl\SetWindowAspectRatio(input_window input_min_aspect input_max_aspect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The aspect ratio is the ratio of width divided by height, e.g. 2560x1600
  would be 1.6. Larger aspect ratios are wider and smaller aspect ratios are
  narrower.

  If, at the time of this request, the window in a fixed-size state, such as
  maximized or fullscreen, the request will be deferred until the window
  exits this state and becomes resizable again.

  On some windowing systems, this request is asynchronous and the new window
  aspect ratio may not have have been applied immediately upon the return of
  this function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window size changes, an SDL_EVENT_WINDOW_RESIZED event will be
  emitted with the new window dimensions. Note that the new dimensions may
  not match the exact aspect ratio requested, as some windowing systems can
  restrict the window size in certain scenarios (e.g. constraining the size
  of the content area to remain within the usable desktop bounds).
  Additionally, as this is just a request, it can be denied by the windowing
  system.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowAspectRatio
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:3244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3244)

  Source: [SDL_video.h:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1898) · [LMX adapter: ui.lm2:14792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14792) · [SDL_video.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1937) · [LMX adapter: ui.lm2:14792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14792)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b05f5e9aa2251169).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowAspectRatio](https://wiki.libsdl.org/SDL3/SDL_SetWindowAspectRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L14916)

  Set the border state of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L14916):**

  ```lm2
  ui\window\sdl\SetWindowBordered(input_window input_bordered)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will add or remove the window's `SDL_WINDOW_BORDERLESS` flag and add
  or remove the border from the actual window. This is a no-op if the
  window's border already matches the requested state.

  You can't change the border state of a fullscreen window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **C implementation:** [SDL_video.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3114)

  Source: [SDL_video.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2091) · [LMX adapter: ui.lm2:14907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14907) · [SDL_video.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2111) · [LMX adapter: ui.lm2:14907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9ee2552cbd3a9129).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowBordered](https://wiki.libsdl.org/SDL3/SDL_SetWindowBordered) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L14955)

  Request that the window's fullscreen state be changed.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L14955):**

  ```lm2
  ui\window\sdl\SetWindowFullscreen(input_window input_fullscreen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default a window in fullscreen state uses borderless fullscreen desktop
  mode, but a specific exclusive display mode can be set using
  SDL_SetWindowFullscreenMode().

  On some windowing systems this request is asynchronous and the new
  fullscreen state may not have have been applied immediately upon the return
  of this function. If an immediate change is required, call SDL_SyncWindow()
  to block until the changes have taken effect.

  When the window state changes, an SDL_EVENT_WINDOW_ENTER_FULLSCREEN or
  SDL_EVENT_WINDOW_LEAVE_FULLSCREEN event will be emitted. Note that, as this
  is just a request, it can be denied by the windowing system.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFullscreenMode
  sa: SDL_SetWindowFullscreenMode
  sa: SDL_SyncWindow
  sa: SDL_WINDOW_FULLSCREEN

  </details>

  **C implementation:** [SDL_video.c:3560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3560)

  Source: [SDL_video.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2330) · [LMX adapter: ui.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14946) · [SDL_video.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2360) · [LMX adapter: ui.lm2:14946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14946)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c9eb72915c3d087f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFullscreen](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreen) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15072)

  Set the display mode to use when a window is visible and fullscreen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L15072):**

  ```lm2
  ui\window\sdl\SetWindowFullscreenMode(input_window input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This only affects the display mode used when the window is fullscreen. To
  change the window size when the window is not fullscreen, use
  SDL_SetWindowSize().

  If the window is currently in the fullscreen state, this request is
  asynchronous on some windowing systems and the new mode dimensions may not
  be applied immediately upon the return of this function. If an immediate
  change is required, call SDL_SyncWindow() to block until the changes have
  taken effect.

  When the new mode takes effect, an SDL_EVENT_WINDOW_RESIZED and/or an
  SDL_EVENT_WINDOW_PIXEL_SIZE_CHANGED event will be emitted with the new mode
  dimensions.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFullscreenMode
  sa: SDL_SetWindowFullscreen
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2137)

  Source: [SDL_video.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1001) · [LMX adapter: ui.lm2:15061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15061) · [SDL_video.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1034) · [LMX adapter: ui.lm2:15061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15061)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_266fbb9e25c78513).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFullscreenMode](https://wiki.libsdl.org/SDL3/SDL_SetWindowFullscreenMode) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14831)

  Set the maximum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L14831):**

  ```lm2
  ui\window\sdl\SetWindowMaximumSize(input_window input_max_w input_max_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMaximumSize
  sa: SDL_SetWindowMinimumSize

  </details>

  **C implementation:** [SDL_video.c:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3377)

  Source: [SDL_video.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2053) · [LMX adapter: ui.lm2:14821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14821) · [SDL_video.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2069) · [LMX adapter: ui.lm2:14821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14821)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8df228192c58f725).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMaximumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMaximumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14845)

  Set the minimum size of a window's client area.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L14845):**

  ```lm2
  ui\window\sdl\SetWindowMinimumSize(input_window input_min_w input_min_h)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMinimumSize
  sa: SDL_SetWindowMaximumSize

  </details>

  **C implementation:** [SDL_video.c:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3338)

  Source: [SDL_video.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2015) · [LMX adapter: ui.lm2:14835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14835) · [SDL_video.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2031) · [LMX adapter: ui.lm2:14835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14835)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fdd4c63733202b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowMinimumSize](https://wiki.libsdl.org/SDL3/SDL_SetWindowMinimumSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L14873)

  Request that the window's position be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L14873):**

  ```lm2
  ui\window\sdl\SetWindowPosition(input_window input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the window is in an exclusive fullscreen or maximized state, this
  request has no effect.

  This can be used to reposition fullscreen-desktop windows onto a different
  display, however, as exclusive fullscreen windows are locked to a specific
  display, they can only be repositioned programmatically via
  SDL_SetWindowFullscreenMode().

  On some windowing systems this request is asynchronous and the new
  coordinates may not have have been applied immediately upon the return of
  this function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window position changes, an SDL_EVENT_WINDOW_MOVED event will be
  emitted with the window's new coordinates. Note that the new coordinates
  may not match the exact coordinates requested, as some windowing systems
  can restrict the position of the window in certain scenarios (e.g.
  constraining the position so the window is always within desktop bounds).
  Additionally, as this is just a request, it can be denied by the windowing
  system.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowPosition
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2987)

  Source: [SDL_video.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1749) · [LMX adapter: ui.lm2:14863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14863) · [SDL_video.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1788) · [LMX adapter: ui.lm2:14863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14863)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c898a040f733c627).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowPosition](https://wiki.libsdl.org/SDL3/SDL_SetWindowPosition) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L15015)

  Set the user-resizable state of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L15015):**

  ```lm2
  ui\window\sdl\SetWindowResizable(input_window input_resizable)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will add or remove the window's `SDL_WINDOW_RESIZABLE` flag and
  allow/disallow user resizing of the window. This is a no-op if the window's
  resizable state already matches the requested state.

  You can't change the resizable state of a fullscreen window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **C implementation:** [SDL_video.c:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3137)

  Source: [SDL_video.h:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2113) · [LMX adapter: ui.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15006) · [SDL_video.h:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2133) · [LMX adapter: ui.lm2:15006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15006)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_21ed464e78fa040d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowResizable](https://wiki.libsdl.org/SDL3/SDL_SetWindowResizable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14859)

  Request that the size of a window's client area be set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L14859):**

  ```lm2
  ui\window\sdl\SetWindowSize(input_window input_w input_h)
  ```

  <a id="worked-capi_c9520de41834a2f3"></a>
  **LMX example · `SDL_SetWindowSize`**

  Record the answer from `SetWindowSize` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowSize(window w h)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If the window is in a fullscreen or maximized state, this request has no
  effect.

  To change the exclusive fullscreen mode of a window, use
  SDL_SetWindowFullscreenMode().

  On some windowing systems, this request is asynchronous and the new window
  size may not have have been applied immediately upon the return of this
  function. If an immediate change is required, call SDL_SyncWindow() to
  block until the changes have taken effect.

  When the window size changes, an SDL_EVENT_WINDOW_RESIZED event will be
  emitted with the new window dimensions. Note that the new dimensions may
  not match the exact size requested, as some windowing systems can restrict
  the window size in certain scenarios (e.g. constraining the size of the
  content area to remain within the usable desktop bounds). Additionally, as
  this is just a request, it can be denied by the windowing system.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSize
  sa: SDL_SetWindowFullscreenMode
  sa: SDL_SyncWindow

  </details>

  **C implementation:** [SDL_video.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3184)

  Source: [SDL_video.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1815) · [LMX adapter: ui.lm2:14849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14849) · [SDL_video.h:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1850) · [LMX adapter: ui.lm2:14849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14849)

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

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15397)

  Get the EGL surface associated with the window.

  **Result:** the EGLSurface pointer associated with the window, or NULL on
  failure.

  **Call shape [`SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15397):**

  ```lm2
  ui\window\sdl\EGL_GetWindowSurface(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:5568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5568)

  Source: [SDL_video.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3364) · [LMX adapter: ui.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15390) · [SDL_video.h:3375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3375) · [LMX adapter: ui.lm2:15390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15390)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0a1b1b4ad2988a0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_EGL_GetWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15274)

  Get the current system theme.

  **Result:** the current system theme, light, dark, or unknown.

  **Call shape [`SDL_GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L15274):**

  ```lm2
  ui\window\sdl\GetSystemTheme()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-787)

  Source: [SDL_video.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-606) · [LMX adapter: ui.lm2:15267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15267) · [SDL_video.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-615) · [LMX adapter: ui.lm2:15267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90e5604348a9e346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetSystemTheme](https://wiki.libsdl.org/SDL3/SDL_GetSystemTheme) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15455)

  Get the window flags.

  **Result:** a mask of the SDL_WindowFlags associated with `window`.

  **Call shape [`SDL_GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L15455):**

  ```lm2
  ui\window\sdl\GetWindowFlags(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateWindow
  sa: SDL_HideWindow
  sa: SDL_MaximizeWindow
  sa: SDL_MinimizeWindow
  sa: SDL_SetWindowFullscreen
  sa: SDL_SetWindowMouseGrab
  sa: SDL_SetWindowFillDocument
  sa: SDL_ShowWindow

  </details>

  **C implementation:** [SDL_video.c:2925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2925)

  Source: [SDL_video.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1668) · [LMX adapter: ui.lm2:15448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15448) · [SDL_video.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1687) · [LMX adapter: ui.lm2:15448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15448)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8584ef9c2878d3fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFlags](https://wiki.libsdl.org/SDL3/SDL_GetWindowFlags) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15496)

  Get the opacity of a window.

  **Result:** the opacity, (0.0f - transparent, 1.0f - opaque), or -1.0f on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L15496):**

  ```lm2
  ui\window\sdl\GetWindowOpacity(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If transparency isn't supported on this platform, opacity will be returned
  as 1.0f without error.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowOpacity

  </details>

  **C implementation:** [SDL_video.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3820)

  Source: [SDL_video.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2707) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481) · [SDL_video.h:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2723) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f8234fb42b6b755).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_GetWindowOpacity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15433)

  Get the state of the progress bar for the given window’s taskbar icon.

  **Result:** the progress state, or `SDL_PROGRESS_STATE_INVALID` on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L15433):**

  ```lm2
  ui\window\sdl\GetWindowProgressState(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_video.c:4208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4208)

  Source: [SDL_video.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2957) · [LMX adapter: ui.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15425) · [SDL_video.h:2968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2968) · [LMX adapter: ui.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_826320b2e9fe1c91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15511)

  Get the value of the progress bar for the given window’s taskbar icon.

  **Result:** the progress value in the range of [0.0f - 1.0f], or -1.0f on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L15511):**

  ```lm2
  ui\window\sdl\GetWindowProgressValue(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_video.c:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4234)

  Source: [SDL_video.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2985) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481) · [SDL_video.h:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2996) · [LMX adapter: ui.lm2:15481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dcb5a97fd6a402fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_GetWindowProgressValue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15444)

  Get the properties associated with a window.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L15444):**

  ```lm2
  ui\window\sdl\GetWindowProperties(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The following read-only properties are provided by SDL:

  - `SDL_PROP_WINDOW_SHAPE_POINTER`: the surface associated with a shaped
  window
  - `SDL_PROP_WINDOW_HDR_ENABLED_BOOLEAN`: true if the window has HDR
  headroom above the SDR white point. This property can change dynamically
  when SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.
  - `SDL_PROP_WINDOW_SDR_WHITE_LEVEL_FLOAT`: the value of SDR white in the
  SDL_COLORSPACE_SRGB_LINEAR colorspace. On Windows this corresponds to the
  SDR white level in scRGB colorspace, and on Apple platforms this is
  always 1.0 for EDR content. This property can change dynamically when
  SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.
  - `SDL_PROP_WINDOW_HDR_HEADROOM_FLOAT`: the additional high dynamic range
  that can be displayed, in terms of the SDR white point. When HDR is not
  enabled, this will be 1.0. This property can change dynamically when
  SDL_EVENT_WINDOW_HDR_STATE_CHANGED is sent.

  On Android:

  - `SDL_PROP_WINDOW_ANDROID_WINDOW_POINTER`: the ANativeWindow associated
  with the window
  - `SDL_PROP_WINDOW_ANDROID_SURFACE_POINTER`: the EGLSurface associated with
  the window

  On iOS:

  - `SDL_PROP_WINDOW_UIKIT_WINDOW_POINTER`: the `(__unsafe_unretained)`
  UIWindow associated with the window
  - `SDL_PROP_WINDOW_UIKIT_METAL_VIEW_TAG_NUMBER`: the NSInteger tag
  associated with metal views on the window
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_FRAMEBUFFER_NUMBER`: the OpenGL view's
  framebuffer object. It must be bound when rendering to the screen using
  OpenGL.
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_RENDERBUFFER_NUMBER`: the OpenGL view's
  renderbuffer object. It must be bound when SDL_GL_SwapWindow is called.
  - `SDL_PROP_WINDOW_UIKIT_OPENGL_RESOLVE_FRAMEBUFFER_NUMBER`: the OpenGL
  view's resolve framebuffer, when MSAA is used.

  On KMS/DRM:

  - `SDL_PROP_WINDOW_KMSDRM_DEVICE_INDEX_NUMBER`: the device index associated
  with the window (e.g. the X in /dev/dri/cardX)
  - `SDL_PROP_WINDOW_KMSDRM_DRM_FD_NUMBER`: the DRM FD associated with the
  window
  - `SDL_PROP_WINDOW_KMSDRM_GBM_DEVICE_POINTER`: the GBM device associated
  with the window

  On macOS:

  - `SDL_PROP_WINDOW_COCOA_WINDOW_POINTER`: the `(__unsafe_unretained)`
  NSWindow associated with the window
  - `SDL_PROP_WINDOW_COCOA_METAL_VIEW_TAG_NUMBER`: the NSInteger tag
  associated with metal views on the window

  On OpenVR:

  - `SDL_PROP_WINDOW_OPENVR_OVERLAY_ID_NUMBER`: the OpenVR Overlay Handle ID
  for the associated overlay window.

  On Vivante:

  - `SDL_PROP_WINDOW_VIVANTE_DISPLAY_POINTER`: the EGLNativeDisplayType
  associated with the window
  - `SDL_PROP_WINDOW_VIVANTE_WINDOW_POINTER`: the EGLNativeWindowType
  associated with the window
  - `SDL_PROP_WINDOW_VIVANTE_SURFACE_POINTER`: the EGLSurface associated with
  the window

  On Windows:

  - `SDL_PROP_WINDOW_WIN32_HWND_POINTER`: the HWND associated with the window
  - `SDL_PROP_WINDOW_WIN32_HDC_POINTER`: the HDC associated with the window
  - `SDL_PROP_WINDOW_WIN32_INSTANCE_POINTER`: the HINSTANCE associated with
  the window

  On Wayland:

  Note: The `xdg_*` window objects do not internally persist across window
  show/hide calls. They will be null if the window is hidden and must be
  queried each time it is shown.

  - `SDL_PROP_WINDOW_WAYLAND_DISPLAY_POINTER`: the wl_display associated with
  the window
  - `SDL_PROP_WINDOW_WAYLAND_SURFACE_POINTER`: the wl_surface associated with
  the window
  - `SDL_PROP_WINDOW_WAYLAND_VIEWPORT_POINTER`: the wp_viewport associated
  with the window
  - `SDL_PROP_WINDOW_WAYLAND_EGL_WINDOW_POINTER`: the wl_egl_window
  associated with the window
  - `SDL_PROP_WINDOW_WAYLAND_XDG_SURFACE_POINTER`: the xdg_surface associated
  with the window
  - `SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_POINTER`: the xdg_toplevel role
  associated with the window
  - 'SDL_PROP_WINDOW_WAYLAND_XDG_TOPLEVEL_EXPORT_HANDLE_STRING': the export
  handle associated with the window
  - `SDL_PROP_WINDOW_WAYLAND_XDG_POPUP_POINTER`: the xdg_popup role
  associated with the window
  - `SDL_PROP_WINDOW_WAYLAND_XDG_POSITIONER_POINTER`: the xdg_positioner
  associated with the window, in popup mode

  On X11:

  - `SDL_PROP_WINDOW_X11_DISPLAY_POINTER`: the X11 Display associated with
  the window
  - `SDL_PROP_WINDOW_X11_SCREEN_NUMBER`: the screen number associated with
  the window
  - `SDL_PROP_WINDOW_X11_WINDOW_NUMBER`: the X11 Window associated with the
  window

  On Emscripten:

  - `SDL_PROP_WINDOW_EMSCRIPTEN_CANVAS_ID_STRING`: the id the canvas element
  will have
  - `SDL_PROP_WINDOW_EMSCRIPTEN_KEYBOARD_ELEMENT_STRING`: the keyboard
  element that associates keyboard events to this window

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2915)

  Source: [SDL_video.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1501) · [LMX adapter: ui.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15437) · [SDL_video.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1628) · [LMX adapter: ui.lm2:15437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bef16e475916e914).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowProperties](https://wiki.libsdl.org/SDL3/SDL_GetWindowProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15617)

  Get the SDL surface associated with the window.

  **Result:** the surface associated with the window, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15617):**

  ```lm2
  ui\window\sdl\GetWindowSurface(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A new surface will be created with the optimal format for the window, if
  necessary. This surface will be freed when the window is destroyed. Do not
  free this surface.

  This surface will be invalidated if the window is resized. After resizing a
  window this function must be called again to return a valid surface.

  You may not combine this with 3D or the rendering API on this window.

  This function is affected by `SDL_HINT_FRAMEBUFFER_ACCELERATION`.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DestroyWindowSurface
  sa: SDL_WindowHasSurface
  sa: SDL_UpdateWindowSurface
  sa: SDL_UpdateWindowSurfaceRects

  </details>

  **C implementation:** [SDL_video.c:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3710)

  Source: [SDL_video.h:2408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2408) · [LMX adapter: ui.lm2:15610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15610) · [SDL_video.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2435) · [LMX adapter: ui.lm2:15610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15610)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_27279b020fe1b8e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSurface](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15134)

  Get VSync for the window surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L15134):**

  ```lm2
  ui\window\sdl\GetWindowSurfaceVSync(input_window input_vsync)
  ```

  <a id="worked-capi_8ebc3e4c6c462dd1"></a>
  **LMX example · `SDL_GetWindowSurfaceVSync`**

  Record the answer from `GetWindowSurfaceVSync` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GetWindowSurfaceVSync(window vsync)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowSurfaceVSync

  </details>

  **C implementation:** [SDL_video.c:3740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3740)

  Source: [SDL_video.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2466) · [LMX adapter: ui.lm2:15124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15124) · [SDL_video.h:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2481) · [LMX adapter: ui.lm2:15124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8ebc3e4c6c462dd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_GetWindowSurfaceVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15477)

  Get the title of a window.

  **Result:** the title of the window in UTF-8 format or "" if there is no
  title.

  **Call shape [`SDL_GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L15477):**

  ```lm2
  ui\window\sdl\GetWindowTitle(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowTitle

  </details>

  **C implementation:** [SDL_video.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2957)

  Source: [SDL_video.h:1707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1707) · [LMX adapter: ui.lm2:15470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15470) · [SDL_video.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1720) · [LMX adapter: ui.lm2:15470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15470)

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

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L15043)

  Set the icon for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L15043):**

  ```lm2
  ui\window\sdl\SetWindowIcon(input_window input_icon)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this function is passed a surface with alternate representations added
  using SDL_AddSurfaceAlternateImage(), the surface will be interpreted as
  the content to be used for 100% display scale, and the alternate
  representations will be used for high DPI situations. For example, if the
  original surface is 32x32, then on a 2x macOS display or 200% display scale
  on Windows, a 64x64 version of the image will be used, if available. If a
  matching version of the image isn't available, the closest larger size
  image will be downscaled to the appropriate size and be used instead, if
  available. Otherwise, the closest smaller image will be upscaled and be
  used instead.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AddSurfaceAlternateImage

  </details>

  **C implementation:** [SDL_video.c:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2964)

  Source: [SDL_video.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1722) · [LMX adapter: ui.lm2:15034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15034) · [SDL_video.h:1747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1747) · [LMX adapter: ui.lm2:15034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15034)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44eebe73bcbbbac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowIcon](https://wiki.libsdl.org/SDL3/SDL_SetWindowIcon) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14773)

  Set the opacity for a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L14773):**

  ```lm2
  ui\window\sdl\SetWindowOpacity(input_window input_opacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The parameter `opacity` will be clamped internally between 0.0f
  (transparent) and 1.0f (opaque).

  This function also returns false if setting the opacity isn't supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowOpacity

  </details>

  **C implementation:** [SDL_video.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3796)

  Source: [SDL_video.h:2686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2686) · [LMX adapter: ui.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14764) · [SDL_video.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2705) · [LMX adapter: ui.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14764)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_891b9ba628659153).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowOpacity](https://wiki.libsdl.org/SDL3/SDL_SetWindowOpacity) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14745)

  Sets the state of the progress bar for the given window’s taskbar icon.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L14745):**

  ```lm2
  ui\window\sdl\SetWindowProgressState(input_window input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_video.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4188)

  Source: [SDL_video.h:2942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2942) · [LMX adapter: ui.lm2:14736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14736) · [SDL_video.h:2955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2955) · [LMX adapter: ui.lm2:14736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dc31e7632f2bc450).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowProgressState](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressState) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14787)

  Sets the value of the progress bar for the given window’s taskbar icon.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L14787):**

  ```lm2
  ui\window\sdl\SetWindowProgressValue(input_window input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  </details>

  **C implementation:** [SDL_video.c:4216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4216)

  Source: [SDL_video.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2970) · [LMX adapter: ui.lm2:14777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14777) · [SDL_video.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2983) · [LMX adapter: ui.lm2:14777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14777)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9350cb957ccaf223).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowProgressValue](https://wiki.libsdl.org/SDL3/SDL_SetWindowProgressValue) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L15056)

  Set the shape of a transparent window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L15056):**

  ```lm2
  ui\window\sdl\SetWindowShape(input_window input_shape)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This sets the alpha channel of a transparent window and any fully
  transparent areas are also transparent to mouse clicks. If you are using
  something besides the SDL render API, then you are responsible for drawing
  the alpha channel of the window to match the shape alpha channel to get
  consistent cross-platform results.

  The shape is copied inside this function, so you can free it afterwards. If
  your shape surface changes, you should call SDL_SetWindowShape() again to
  update the window. This is an expensive operation, so should be done
  sparingly.

  The window must have been created with the SDL_WINDOW_TRANSPARENT flag.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6173)

  Source: [SDL_video.h:2900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2900) · [LMX adapter: ui.lm2:15047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15047) · [SDL_video.h:2926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2926) · [LMX adapter: ui.lm2:15047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15047)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_38c675e045efb8d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowShape](https://wiki.libsdl.org/SDL3/SDL_SetWindowShape) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14816)

  Toggle VSync for the window surface.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L14816):**

  ```lm2
  ui\window\sdl\SetWindowSurfaceVSync(input_window input_vsync)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When a window surface is created, vsync defaults to
  SDL_WINDOW_SURFACE_VSYNC_DISABLED.

  The `vsync` parameter can be 1 to synchronize present with every vertical
  refresh, 2 to synchronize present with every second vertical refresh, etc.,
  SDL_WINDOW_SURFACE_VSYNC_ADAPTIVE for late swap tearing (adaptive vsync),
  or SDL_WINDOW_SURFACE_VSYNC_DISABLED to disable. Not every value is
  supported by every driver, so you should check the return value to see
  whether the requested setting is supported.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSurfaceVSync

  </details>

  **C implementation:** [SDL_video.c:3730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3730)

  Source: [SDL_video.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2437) · [LMX adapter: ui.lm2:14807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14807) · [SDL_video.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2461) · [LMX adapter: ui.lm2:14807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14807)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4b964f5595c0ea8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowSurfaceVSync](https://wiki.libsdl.org/SDL3/SDL_SetWindowSurfaceVSync) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14759)

  Set the title of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L14759):**

  ```lm2
  ui\window\sdl\SetWindowTitle(input_window input_title)
  ```

  <a id="worked-capi_c88436d0a89c7f8c"></a>
  **LMX example · `SDL_SetWindowTitle`**

  Record the answer from `SetWindowTitle` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\SetWindowTitle(window title)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This string is expected to be in UTF-8 encoding.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowTitle

  </details>

  **C implementation:** [SDL_video.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2932)

  Source: [SDL_video.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1689) · [LMX adapter: ui.lm2:14750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14750) · [SDL_video.h:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1705) · [LMX adapter: ui.lm2:14750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14750)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c88436d0a89c7f8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowTitle](https://wiki.libsdl.org/SDL3/SDL_SetWindowTitle) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose software surface is updated or checked. |
| `rects`, `numrects` | The input array of numrects changed surface rectangles. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15599)

  Copy the window surface to the screen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L15599):**

  ```lm2
  ui\window\sdl\UpdateWindowSurface(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the function you use to reflect any changes to the surface on the
  screen.

  This function is equivalent to the SDL 1.2 API SDL_Flip().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSurface
  sa: SDL_UpdateWindowSurfaceRects

  </details>

  **C implementation:** [SDL_video.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3750)

  Source: [SDL_video.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2483) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2502) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1a3a37802ea5bbb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateWindowSurface](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurface) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15104)

  Copy areas of the window surface to the screen.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L15104):**

  ```lm2
  ui\window\sdl\UpdateWindowSurfaceRects(input_window input_rects input_numrects)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the function you use to reflect changes to portions of the surface
  on the screen.

  This function is equivalent to the SDL 1.2 API SDL_UpdateRects().

  Note that this function will update _at least_ the rectangles specified,
  but this is only intended as an optimization; in practice, this might
  update more of the screen (or all of the screen!), depending on what method
  SDL uses to send pixels to the system.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSurface
  sa: SDL_UpdateWindowSurface

  </details>

  **C implementation:** [SDL_video.c:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3763)

  Source: [SDL_video.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2504) · [LMX adapter: ui.lm2:15092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15092) · [SDL_video.h:2531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2531) · [LMX adapter: ui.lm2:15092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15092)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_66b7a3606367d4e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Raster graphics](https://en.wikipedia.org/wiki/Raster_graphics) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_UpdateWindowSurfaceRects](https://wiki.libsdl.org/SDL3/SDL_UpdateWindowSurfaceRects) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15606)

  Return whether the window has a surface associated with it.

  **Result:** true if there is a surface associated with the window, or false
  otherwise.

  **Call shape [`SDL_WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L15606):**

  ```lm2
  ui\window\sdl\WindowHasSurface(input_window)
  ```

  <a id="worked-capi_4b42b46f466d7ec0"></a>
  **LMX example · `SDL_WindowHasSurface`**

  Record the answer from `WindowHasSurface` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\WindowHasSurface(window)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowSurface

  </details>

  **C implementation:** [SDL_video.c:3703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3703)

  Source: [SDL_video.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2393) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2406) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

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

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15304)

  Prevent the screen from being blanked by a screen saver.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15304):**

  ```lm2
  ui\window\sdl\DisableScreenSaver()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you disable the screensaver, it is automatically re-enabled when SDL
  quits.

  The screensaver is disabled by default, but this may by changed by
  SDL_HINT_VIDEO_ALLOW_SCREENSAVER.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_EnableScreenSaver
  sa: SDL_ScreenSaverEnabled

  </details>

  **C implementation:** [SDL_video.c:4656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4656)

  Source: [SDL_video.h:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3054) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297) · [SDL_video.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3073) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f7e30298aff23c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_DisableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_DisableScreenSaver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14642)

  Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.

  **Call shape [`SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L14642):**

  ```lm2
  ui\window\sdl\EGL_SetAttributeCallbacks(input_platformAttribCallback input_surfaceAttribCallback input_contextAttribCallback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Callbacks that aren't needed can be set to NULL.

  NOTE: These callback pointers will be reset after SDL_GL_ResetAttributes.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:4951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4951)

  Source: [SDL_video.h:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3377) · [LMX adapter: ui.lm2:14629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14629) · [SDL_video.h:3397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3397) · [LMX adapter: ui.lm2:14629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14629)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_609bf7c5e3fe44b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_SetAttributeCallbacks](https://wiki.libsdl.org/SDL3/SDL_EGL_SetAttributeCallbacks) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15311)

  Allow the screen to be blanked by a screen saver.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L15311):**

  ```lm2
  ui\window\sdl\EnableScreenSaver()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DisableScreenSaver
  sa: SDL_ScreenSaverEnabled

  </details>

  **C implementation:** [SDL_video.c:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4640)

  Source: [SDL_video.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3039) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297) · [SDL_video.h:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3052) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58bc677efcf4c2a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnableScreenSaver](https://wiki.libsdl.org/SDL3/SDL_EnableScreenSaver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14656)

  Set an OpenGL window attribute before window creation.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14656):**

  ```lm2
  ui\window\sdl\GL_SetAttribute(input_attr input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the OpenGL attribute `attr` to `value`. The requested
  attributes should be set before creating an OpenGL window. You should use
  SDL_GL_GetAttribute() to check the values after creating the OpenGL
  context, since the values obtained can differ from the requested ones.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_CreateContext
  sa: SDL_GL_GetAttribute
  sa: SDL_GL_ResetAttributes

  </details>

  **C implementation:** [SDL_video.c:5026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5026)

  Source: [SDL_video.h:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3225) · [LMX adapter: ui.lm2:14647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14647) · [SDL_video.h:3246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3246) · [LMX adapter: ui.lm2:14647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14647)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ded2a9d2bd1e1228).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_SetAttribute) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14565)

  Set the swap interval for the current OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L14565):**

  ```lm2
  ui\window\sdl\GL_SetSwapInterval(input_interval)
  ```

  <a id="worked-capi_0b81c4a5c435e9ca"></a>
  **LMX example · `SDL_GL_SetSwapInterval`**

  Request one refresh interval per swap.

  ```lm2
  int: interval := 1
  native_bool: accepted := ui\window\sdl\GL_SetSwapInterval(interval)
  ```

  If the driver rejects the request, `accepted` is false.

  <details>
  <summary>Details from the library documentation</summary>

  Some systems allow specifying -1 for the interval, to enable adaptive
  vsync. Adaptive vsync works the same as vsync, but if you've already missed
  the vertical retrace for a given frame, it swaps buffers immediately, which
  might be less jarring for the user during occasional framerate drops. If an
  application requests adaptive vsync and the system does not support it,
  this function will fail and return false. In such a case, you should
  probably retry the call with 1 for the interval.

  Adaptive vsync is implemented for some glX drivers with
  GLX_EXT_swap_control_tear, and for some Windows drivers with
  WGL_EXT_swap_control_tear.

  Read more on the Khronos wiki:
  https://www.khronos.org/opengl/wiki/Swap_Interval#Adaptive_Vsync

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_GetSwapInterval

  </details>

  **C implementation:** [SDL_video.c:5589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5589)

  Source: [SDL_video.h:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3401) · [LMX adapter: ui.lm2:14557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14557) · [SDL_video.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3430) · [LMX adapter: ui.lm2:14557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14557)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0b81c4a5c435e9ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_SetSwapInterval) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15318)

  Check whether the screensaver is currently enabled.

  **Result:** true if the screensaver is enabled, false if it is disabled.

  **Call shape [`SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L15318):**

  ```lm2
  ui\window\sdl\ScreenSaverEnabled()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The screensaver is disabled by default.

  The default can also be changed using `SDL_HINT_VIDEO_ALLOW_SCREENSAVER`.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_DisableScreenSaver
  sa: SDL_EnableScreenSaver

  </details>

  **C implementation:** [SDL_video.c:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4632)

  Source: [SDL_video.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3021) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297) · [SDL_video.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3037) · [LMX adapter: ui.lm2:15297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15297)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_11554770d5bea874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ScreenSaverEnabled](https://wiki.libsdl.org/SDL3/SDL_ScreenSaverEnabled) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L15002)

  Set the window to always be above the others.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L15002):**

  ```lm2
  ui\window\sdl\SetWindowAlwaysOnTop(input_window input_on_top)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will add or remove the window's `SDL_WINDOW_ALWAYS_ON_TOP` flag. This
  will bring the window to the front and keep the window above the rest.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFlags

  </details>

  **C implementation:** [SDL_video.c:3161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3161)

  Source: [SDL_video.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2135) · [LMX adapter: ui.lm2:14993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14993) · [SDL_video.h:2152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2152) · [LMX adapter: ui.lm2:14993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8002cd5e2b4fe0c8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowAlwaysOnTop](https://wiki.libsdl.org/SDL3/SDL_SetWindowAlwaysOnTop) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L14929)

  Set the window to fill the current document space (Emscripten only).

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L14929):**

  ```lm2
  ui\window\sdl\SetWindowFillDocument(input_window input_fill)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will add or remove the window's `SDL_WINDOW_FILL_DOCUMENT` flag.

  Currently this flag only applies to the Emscripten target.

  When enabled, the canvas element fills the entire document. Resize events
  will be generated as the browser window is resized, as that will adjust the
  canvas size as well. The canvas will cover anything else on the page,
  including any controls provided by Emscripten in its generated HTML file
  (in fact, any elements on the page that aren't the canvas will be moved
  into a hidden `div` element).

  Often times this is desirable for a browser-based game, but it means
  several things that we expect of an SDL window on other platforms might not
  work as expected, such as minimum window sizes and aspect ratios.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.4.0.

  sa: SDL_GetWindowFlags

  </details>

  **C implementation:** [SDL_video.c:3948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3948)

  Source: [SDL_video.h:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2154) · [LMX adapter: ui.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14920) · [SDL_video.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2183) · [LMX adapter: ui.lm2:14920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14920)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_104edc2e65daf1c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowFillDocument](https://wiki.libsdl.org/SDL3/SDL_SetWindowFillDocument) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14731)

  Provide a callback that decides if a window region has special properties.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L14731):**

  ```lm2
  ui\window\sdl\SetWindowHitTest(input_window input_callback input_callback_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Normally windows are dragged and resized by decorations provided by the
  system window manager (a title bar, borders, etc), but for some apps, it
  makes sense to drag them from somewhere else inside the window itself; for
  example, one might have a borderless window that wants to be draggable from
  any part, or simulate its own title bar, etc.

  This function lets the app provide a callback that designates pieces of a
  given window as special. This callback is run during event processing if we
  need to tell the OS to treat a region of the window specially; the use of
  this callback is known as "hit testing."

  Mouse input may not be delivered to your application if it is within a
  special area; the OS will often apply that input to moving the window or
  resizing the window and not deliver it to the application.

  Specifying NULL for a callback disables hit-testing. Hit-testing is
  disabled by default.

  Platforms that don't support this functionality will return false
  unconditionally, even if you're attempting to disable hit-testing.

  Your callback may fire at any time, and its firing does not indicate any
  specific behavior (for example, on Windows, this certainly might fire when
  the OS is deciding whether to drag your window, but it fires for lots of
  other reasons, too, some unrelated to anything you probably care about _and
  when the mouse isn't actually at the location it is testing_). Since this
  can fire at any time, you should try to keep your callback efficient,
  devoid of allocations, etc.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:6159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-6159)

  Source: [SDL_video.h:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2856) · [LMX adapter: ui.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14720) · [SDL_video.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2898) · [LMX adapter: ui.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d1177b1ff1001b4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetWindowHitTest](https://wiki.libsdl.org/SDL3/SDL_SetWindowHitTest) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15087)

  Confines the cursor to the specified area of a window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15087):**

  ```lm2
  ui\window\sdl\SetWindowMouseRect(input_window input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that this does NOT grab the cursor, it only defines the area a cursor
  is restricted to when the window has mouse focus.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowMouseRect
  sa: SDL_GetWindowMouseGrab
  sa: SDL_SetWindowMouseGrab

  </details>

  **C implementation:** [SDL_video.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4102)

  Source: [SDL_video.h:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2647) · [LMX adapter: ui.lm2:15077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15077) · [SDL_video.h:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2667) · [LMX adapter: ui.lm2:15077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15077)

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

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15244)

  Get the currently active EGL config.

  **Result:** the currently active EGL config or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L15244):**

  ```lm2
  ui\window\sdl\EGL_GetCurrentConfig()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:5550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5550)

  Source: [SDL_video.h:3352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3352) · [LMX adapter: ui.lm2:15237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15237) · [SDL_video.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3362) · [LMX adapter: ui.lm2:15237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15237)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2c6d1553b07caaba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetCurrentConfig](https://wiki.libsdl.org/SDL3/SDL_EGL_GetCurrentConfig) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14533)

  Get an EGL library function by name.

  **Result:** a pointer to the named EGL function. The returned pointer should
  be cast to the appropriate function signature.

  **Call shape [`SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14533):**

  ```lm2
  ui\window\sdl\EGL_GetProcAddress(input_proc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an EGL library is loaded, this function allows applications to get entry
  points for EGL functions. This is useful to provide to an EGL API and
  extension loader.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_EGL_GetCurrentDisplay

  </details>

  **C implementation:** [SDL_video.c:4780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4780)

  Source: [SDL_video.h:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3160) · [LMX adapter: ui.lm2:14525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14525) · [SDL_video.h:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3177) · [LMX adapter: ui.lm2:14525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8628d86f9a1f5105).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EGL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_EGL_GetProcAddress) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14670)

  Get the actual value for an attribute from the current context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L14670):**

  ```lm2
  ui\window\sdl\GL_GetAttribute(input_attr input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_ResetAttributes
  sa: SDL_GL_SetAttribute

  </details>

  **C implementation:** [SDL_video.c:5144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5144)

  Source: [SDL_video.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3248) · [LMX adapter: ui.lm2:14661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14661) · [SDL_video.h:3264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3264) · [LMX adapter: ui.lm2:14661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14661)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_90a4b122207659ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetAttribute](https://wiki.libsdl.org/SDL3/SDL_GL_GetAttribute) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15264)

  Get the currently active OpenGL context.

  **Result:** the currently active OpenGL context or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L15264):**

  ```lm2
  ui\window\sdl\GL_GetCurrentContext()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_MakeCurrent

  </details>

  **C implementation:** [SDL_video.c:5523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5523)

  Source: [SDL_video.h:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3326) · [LMX adapter: ui.lm2:15257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15257) · [SDL_video.h:3338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3338) · [LMX adapter: ui.lm2:15257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15257)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0169c8e48f0b40a4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetCurrentContext](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentContext) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15329)

  Get the currently active OpenGL window.

  **Result:** the currently active OpenGL window on success or NULL on failure;
  call SDL_GetError() for more information.

  **Call shape [`SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L15329):**

  ```lm2
  ui\window\sdl\GL_GetCurrentWindow()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:5514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5514)

  Source: [SDL_video.h:3314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3314) · [LMX adapter: ui.lm2:15321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15321) · [SDL_video.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3324) · [LMX adapter: ui.lm2:15321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ce73d5d4f9e35ceb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetCurrentWindow](https://wiki.libsdl.org/SDL3/SDL_GL_GetCurrentWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14541)

  Get an OpenGL function by name.

  **Result:** a pointer to the named OpenGL function. The returned pointer
  should be cast to the appropriate function signature.

  **Call shape [`SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L14541):**

  ```lm2
  ui\window\sdl\GL_GetProcAddress(input_proc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the GL library is loaded at runtime with SDL_GL_LoadLibrary(), then all
  GL functions must be retrieved this way. Usually this is used to retrieve
  function pointers to OpenGL extensions.

  There are some quirks to looking up OpenGL functions that require some
  extra care from the application. If you code carefully, you can handle
  these quirks without any platform-specific code, though:

  - On Windows, function pointers are specific to the current GL context;
  this means you need to have created a GL context and made it current
  before calling SDL_GL_GetProcAddress(). If you recreate your context or
  create a second context, you should assume that any existing function
  pointers aren't valid to use with it. This is (currently) a
  Windows-specific limitation, and in practice lots of drivers don't suffer
  this limitation, but it is still the way the wgl API is documented to
  work and you should expect crashes if you don't respect it. Store a copy
  of the function pointers that comes and goes with context lifespan.
  - On X11, function pointers returned by this function are valid for any
  context, and can even be looked up before a context is created at all.
  This means that, for at least some common OpenGL implementations, if you
  look up a function that doesn't exist, you'll get a non-NULL result that
  is _NOT_ safe to call. You must always make sure the function is actually
  available for a given GL context before calling it, by checking for the
  existence of the appropriate extension with SDL_GL_ExtensionSupported(),
  or verifying that the version of OpenGL you're using offers the function
  as core functionality.
  - Some OpenGL drivers, on all platforms, *will* return NULL if a function
  isn't supported, but you can't count on this behavior. Check for
  extensions you use, and if you get a NULL anyway, act as if that
  extension wasn't available. This is probably a bug in the driver, but you
  can code defensively for this scenario anyhow.
  - Just because you're on Linux/Unix, don't assume you'll be using X11.
  Next-gen display servers are waiting to replace it, and may or may not
  make the same promises about function pointers.
  - OpenGL function pointers must be declared `APIENTRY` as in the example
  code. This will ensure the proper calling convention is followed on
  platforms where this matters (Win32) thereby avoiding stack corruption.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_ExtensionSupported
  sa: SDL_GL_LoadLibrary
  sa: SDL_GL_UnloadLibrary

  </details>

  **C implementation:** [SDL_video.c:4759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4759)

  Source: [SDL_video.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3105) · [LMX adapter: ui.lm2:14525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14525) · [SDL_video.h:3158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3158) · [LMX adapter: ui.lm2:14525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c3c4f5754bc13823).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetProcAddress](https://wiki.libsdl.org/SDL3/SDL_GL_GetProcAddress) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15712)

  Get the swap interval for the current OpenGL context.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L15712):**

  ```lm2
  ui\window\sdl\GL_GetSwapInterval(input_interval)
  ```

  <a id="worked-capi_5b1d698fc2d70a54"></a>
  **LMX example · `SDL_GL_GetSwapInterval`**

  Record the answer from `GL_GetSwapInterval` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_GetSwapInterval(interval)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If the system can't determine the swap interval, or there isn't a valid
  current context, this function will set *interval to 0 as a safe default.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_SetSwapInterval

  </details>

  **C implementation:** [SDL_video.c:5602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5602)

  Source: [SDL_video.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3432) · [LMX adapter: ui.lm2:15703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15703) · [SDL_video.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3451) · [LMX adapter: ui.lm2:15703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15703)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5b1d698fc2d70a54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_GetSwapInterval](https://wiki.libsdl.org/SDL3/SDL_GL_GetSwapInterval) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15284)

  Get the name of the currently initialized video driver.

  **Result:** the name of the current video driver or NULL if no driver has been
  initialized.

  **Call shape [`SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L15284):**

  ```lm2
  ui\window\sdl\GetCurrentVideoDriver()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The names of drivers are all simple, low-ASCII identifiers, like "cocoa",
  "x11" or "windows". These never have Unicode characters, and are not meant
  to be proper names.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumVideoDrivers
  sa: SDL_GetVideoDriver

  </details>

  **C implementation:** [SDL_video.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-760)

  Source: [SDL_video.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-587) · [LMX adapter: ui.lm2:15277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15277) · [SDL_video.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-604) · [LMX adapter: ui.lm2:15277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_36829273fa2d2295).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentVideoDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15294)

  Get the number of video drivers compiled into SDL.

  **Result:** the number of built in video drivers.

  **Call shape [`SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L15294):**

  ```lm2
  ui\window\sdl\GetNumVideoDrivers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetVideoDriver

  </details>

  **C implementation:** [SDL_video.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-577)

  Source: [SDL_video.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-552) · [LMX adapter: ui.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15287) · [SDL_video.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-563) · [LMX adapter: ui.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15287)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c5fc7f2d9f847bd3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumVideoDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumVideoDrivers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14553)

  Get the name of a built in video driver.

  **Result:** the name of the video driver with the given **index**, or NULL if
  index is out of bounds.

  **Call shape [`SDL_GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L14553):**

  ```lm2
  ui\window\sdl\GetVideoDriver(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The video drivers are presented in the order in which they are normally
  checked during initialization.

  The names of drivers are all simple, low-ASCII identifiers, like "cocoa",
  "x11" or "windows". These never have Unicode characters, and are not meant
  to be proper names.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumVideoDrivers

  </details>

  **C implementation:** [SDL_video.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-605)

  Source: [SDL_video.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-565) · [LMX adapter: ui.lm2:14546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14546) · [SDL_video.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-585) · [LMX adapter: ui.lm2:14546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14546)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_84f28b5566501b4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetVideoDriver](https://wiki.libsdl.org/SDL3/SDL_GetVideoDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14498)

  Get a window from a stored ID.

  **Result:** the window associated with `id` or NULL if it doesn't exist; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L14498):**

  ```lm2
  ui\window\sdl\GetWindowFromID(input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The numeric ID is what SDL_WindowEvent references, and is necessary to map
  these events to specific SDL_Window objects.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowID

  </details>

  **C implementation:** [SDL_video.c:2889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2889)

  Source: [SDL_video.h:1468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1468) · [LMX adapter: ui.lm2:14491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14491) · [SDL_video.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1484) · [LMX adapter: ui.lm2:14491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14491)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6d24cf13e5e7c14b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowFromID](https://wiki.libsdl.org/SDL3/SDL_GetWindowFromID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15222)

  Get the raw ICC profile data for the screen the window is currently on.

  **Result:** the raw ICC profile data on success or NULL on failure; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L15222):**

  ```lm2
  ui\window\sdl\GetWindowICCProfile(input_window input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2187)

  Source: [SDL_video.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1052) · [LMX adapter: ui.lm2:15212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15212) · [SDL_video.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1065) · [LMX adapter: ui.lm2:15212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15212)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_877ea54c41c6826c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowICCProfile](https://wiki.libsdl.org/SDL3/SDL_GetWindowICCProfile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15466)

  Get the numeric ID of a window.

  **Result:** the ID of the window on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L15466):**

  ```lm2
  ui\window\sdl\GetWindowID(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The numeric ID is what SDL_WindowEvent references, and is necessary to map
  these events to specific SDL_Window objects.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetWindowFromID

  </details>

  **C implementation:** [SDL_video.c:2882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2882)

  Source: [SDL_video.h:1450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1450) · [LMX adapter: ui.lm2:15459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15459) · [SDL_video.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1466) · [LMX adapter: ui.lm2:15459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15459)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b663f1d6ea172c94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowID](https://wiki.libsdl.org/SDL3/SDL_GetWindowID) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15639)

  Get the mouse confinement rectangle of a window.

  **Result:** a pointer to the mouse confinement rectangle of a window, or NULL
  if there isn't one.

  **Call shape [`SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L15639):**

  ```lm2
  ui\window\sdl\GetWindowMouseRect(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowMouseRect
  sa: SDL_GetWindowMouseGrab
  sa: SDL_SetWindowMouseGrab

  </details>

  **C implementation:** [SDL_video.c:4123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4123)

  Source: [SDL_video.h:2669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2669) · [LMX adapter: ui.lm2:15632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15632) · [SDL_video.h:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2684) · [LMX adapter: ui.lm2:15632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15632)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_02f0415607aac07e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowMouseRect](https://wiki.libsdl.org/SDL3/SDL_GetWindowMouseRect) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L15029)

  Get the safe area for this window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L15029):**

  ```lm2
  ui\window\sdl\GetWindowSafeArea(input_window input_rect)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Some devices have portions of the screen which are partially obscured or
  not interactive, possibly due to on-screen controls, curved edges, camera
  notches, TV overscan, etc. This function provides the area of the window
  which is safe to have interactable content. You should continue rendering
  into the rest of the window, but it should not contain visually important
  or interactable content.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4364)

  Source: [SDL_video.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1876) · [LMX adapter: ui.lm2:15020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15020) · [SDL_video.h:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1896) · [LMX adapter: ui.lm2:15020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6348dcd7e8ad8df5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindowSafeArea](https://wiki.libsdl.org/SDL3/SDL_GetWindowSafeArea) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15699)

  Get a list of valid windows.

  **Result:** a NULL terminated array of SDL_Window pointers or NULL on failure;
  call SDL_GetError() for more information. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L15699):**

  ```lm2
  ui\window\sdl\GetWindows(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-2243)

  Source: [SDL_video.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1081) · [LMX adapter: ui.lm2:15691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15691) · [SDL_video.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-1095) · [LMX adapter: ui.lm2:15691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_501185f51fde4e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetWindows](https://wiki.libsdl.org/SDL3/SDL_GetWindows) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | Window is the target for buffer swapping, synchronization or notification. MakeCurrent binds it to the supplied OpenGL context. |
| `operation` | SDL_FlashOperation selects how to draw attention to the window. |
| `extension`, `path` | Extension is the OpenGL extension name to test; path is the library to load, with NULL selecting the system default. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14701)

  Request a window to demand attention from the user.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L14701):**

  ```lm2
  ui\window\sdl\FlashWindow(input_window input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4176)

  Source: [SDL_video.h:2928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2928) · [LMX adapter: ui.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14692) · [SDL_video.h:2940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2940) · [LMX adapter: ui.lm2:14692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14692)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12e29b306a54150f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_FlashWindow](https://wiki.libsdl.org/SDL3/SDL_FlashWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14510)

  Check if an OpenGL extension is supported for the current context.

  **Result:** true if the extension is supported, false otherwise.

  **Call shape [`SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L14510):**

  ```lm2
  ui\window\sdl\GL_ExtensionSupported(input_extension)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function operates on the current GL context; you must have created a
  context and it must be current before calling this function. Do not assume
  that all contexts you create will have the same set of extensions
  available, or that recreating an existing context will offer the same
  extensions again.

  While it's probably not a massive overhead, this function is not an O(1)
  operation. Check the extensions you care about after creating the GL
  context and save that information somewhere instead of calling the function
  every time you need to know.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:4835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4835)

  Source: [SDL_video.h:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3190) · [LMX adapter: ui.lm2:14503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14503) · [SDL_video.h:3211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3211) · [LMX adapter: ui.lm2:14503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14503)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_becfacc3e4b47719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_ExtensionSupported](https://wiki.libsdl.org/SDL3/SDL_GL_ExtensionSupported) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14521)

  Dynamically load an OpenGL library.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L14521):**

  ```lm2
  ui\window\sdl\GL_LoadLibrary(input_path)
  ```

  <a id="worked-capi_bee34dcccf7ecdf6"></a>
  **LMX example · `SDL_GL_LoadLibrary`**

  Record the answer from `GL_LoadLibrary` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := ui\window\sdl\GL_LoadLibrary(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This should be done after initializing the video driver, but before
  creating any OpenGL windows. If no OpenGL library is loaded, the default
  library will be loaded upon creation of the first OpenGL window.

  If you do this, you need to retrieve all of the GL functions used in your
  program from the dynamic library using SDL_GL_GetProcAddress().

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_GetProcAddress
  sa: SDL_GL_UnloadLibrary

  </details>

  **C implementation:** [SDL_video.c:4731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4731)

  Source: [SDL_video.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3081) · [LMX adapter: ui.lm2:14514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14514) · [SDL_video.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3103) · [LMX adapter: ui.lm2:14514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bee34dcccf7ecdf6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_LoadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_LoadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14715)

  Set up an OpenGL context for rendering into an OpenGL window.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L14715):**

  ```lm2
  ui\window\sdl\GL_MakeCurrent(input_window input_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The context must have been created with a compatible window.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_CreateContext

  </details>

  **C implementation:** [SDL_video.c:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5478)

  Source: [SDL_video.h:3296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3296) · [LMX adapter: ui.lm2:14706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14706) · [SDL_video.h:3312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3312) · [LMX adapter: ui.lm2:14706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-14706)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6a0e855ab20ac364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_MakeCurrent](https://wiki.libsdl.org/SDL3/SDL_GL_MakeCurrent) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15529)

  Update a window with OpenGL rendering.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L15529):**

  ```lm2
  ui\window\sdl\GL_SwapWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is used with double-buffered OpenGL contexts, which are the default.

  On macOS, make sure you bind 0 to the draw framebuffer before swapping the
  window, otherwise nothing will happen. If you aren't using
  glBindFramebuffer(), this is the default and you won't have to do anything
  extra.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_video.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-5621)

  Source: [SDL_video.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3453) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3471) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3a39e7e961937190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_SwapWindow](https://wiki.libsdl.org/SDL3/SDL_GL_SwapWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15592)

  Block until any pending window state is finalized.

  **Result:** true on success or false if the operation timed out before the
  window was in the requested state.

  **Call shape [`SDL_SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L15592):**

  ```lm2
  ui\window\sdl\SyncWindow(input_window)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On asynchronous windowing systems, this acts as a synchronization barrier
  for pending window state. It will attempt to wait until any pending window
  state has been applied and is guaranteed to return within finite time. Note
  that for how long it can potentially block depends on the underlying window
  system, as window state changes may involve somewhat lengthy animations
  that must complete before the window is in its final requested state.

  On windowing systems where changes are immediate, this does nothing.

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetWindowSize
  sa: SDL_SetWindowPosition
  sa: SDL_SetWindowFullscreen
  sa: SDL_MinimizeWindow
  sa: SDL_MaximizeWindow
  sa: SDL_RestoreWindow
  sa: SDL_HINT_VIDEO_SYNC_WINDOW_OPERATIONS

  </details>

  **C implementation:** [SDL_video.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-3595)

  Source: [SDL_video.h:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2362) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515) · [SDL_video.h:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-2391) · [LMX adapter: ui.lm2:15515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea0c17ac0015abe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Window (computing)](https://en.wikipedia.org/wiki/Window_%28computing%29) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SyncWindow](https://wiki.libsdl.org/SDL3/SDL_SyncWindow) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Resets attributes for newly created OpenGL contexts to their defaults.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15344)

  Reset all previously set OpenGL context attributes to their default values.

  **Call shape [`SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L15344):**

  ```lm2
  ui\window\sdl\GL_ResetAttributes()
  ```

  <a id="worked-capi_c571ba5a39a02311"></a>
  **LMX example · `SDL_GL_ResetAttributes`**

  Call `GL_ResetAttributes` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\window\sdl\GL_ResetAttributes()
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_GetAttribute
  sa: SDL_GL_SetAttribute

  </details>

  **C implementation:** [SDL_video.c:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4965)

  Source: [SDL_video.h:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3213) · [LMX adapter: ui.lm2:15339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15339) · [SDL_video.h:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3223) · [LMX adapter: ui.lm2:15339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15339)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c571ba5a39a02311).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_ResetAttributes](https://wiki.libsdl.org/SDL3/SDL_GL_ResetAttributes) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Releases the OpenGL library loaded by SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15350)

  Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().

  **Call shape [`SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L15350):**

  ```lm2
  ui\window\sdl\GL_UnloadLibrary()
  ```

  <a id="worked-capi_55c7e2612ae9e3ce"></a>
  **LMX example · `SDL_GL_UnloadLibrary`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      ui\window\sdl\GL_UnloadLibrary()
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `GL_UnloadLibrary`.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This function should only be called on the main thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GL_LoadLibrary

  </details>

  **C implementation:** [SDL_video.c:4804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=en#line-4804)

  Source: [SDL_video.h:3179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3179) · [LMX adapter: ui.lm2:15339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15339) · [SDL_video.h:3188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_video.h&lang=en#line-3188) · [LMX adapter: ui.lm2:15339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-15339)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55c7e2612ae9e3ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: OpenGL](https://en.wikipedia.org/wiki/OpenGL) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GL_UnloadLibrary](https://wiki.libsdl.org/SDL3/SDL_GL_UnloadLibrary) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

[All operator groups](../operators.en.md)
