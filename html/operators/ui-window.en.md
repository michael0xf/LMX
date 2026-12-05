# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\window`.

Create a window with dimensions and properties, then service events and update its state in response to the user. Position, visibility and display mode are separate settings; destroying the window ends the resource lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`ui\window\SDL_CreatePopupWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44803) — Create a child popup window of the specified parent window.
- [`ui\window\SDL_CreateWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45118) — Create a window with the specified dimensions and flags.
- [`ui\window\SDL_CreateWindowWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45150) — Create a window with the specified properties.
- [`ui\window\SDL_GL_CreateContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45963) — Create an OpenGL context for an OpenGL window, and make it current.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | The window, its surface or the OpenGL context released by the corresponding Destroy function. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | The nearest-fullscreen-mode query takes a display, dimensions and refresh rate in hertz. The flag includes high-density modes; closest receives the found mode. |

- [`ui\window\SDL_DestroyWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45439)
- [`ui\window\SDL_DestroyWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45451) — Destroy the surface associated with the window.
- [`ui\window\SDL_GL_DestroyContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45975) — Delete an OpenGL context.
- [`ui\window\SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46846) — Get the closest match to the requested display mode.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

Window selects the window for a keyboard/mouse-grab or parent query. GetGrabbedWindow takes no arguments and returns the grabbed window.

- [`ui\window\SDL_GetGrabbedWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47990) — Get the window that currently has an input grab enabled.
- [`ui\window\SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50493) — Get a window's keyboard grab mode.
- [`ui\window\SDL_GetWindowMouseGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50533) — Get a window's mouse grab mode.
- [`ui\window\SDL_GetWindowParent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50569) — Get parent of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to show, hide, minimize, maximize or raise. |
| `x`, `y` | The input system-menu position in window-client coordinates. |

- [`ui\window\SDL_HideWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51143)
- [`ui\window\SDL_MaximizeWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51963) — Request that the window be made as large as possible.
- [`ui\window\SDL_MinimizeWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52011) — Request that the window be minimized to an iconic representation.
- [`ui\window\SDL_RaiseWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52540)
- [`ui\window\SDL_RestoreWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53613) — Request that the size and position of a minimized or maximized window be restored.
- [`ui\window\SDL_ShowWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55935)
- [`ui\window\SDL_ShowWindowSystemMenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55947) — Display the system-level window menu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to modify. |
| `focusable`, `grabbed`, `modal` | Enables focusability, input grabbing or window modality. |
| `parent` | The new parent window. |

- [`ui\window\SDL_SetWindowFocusable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55446) — Set whether the window may have input focus.
- [`ui\window\SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55512) — Set a window's keyboard grab mode.
- [`ui\window\SDL_SetWindowModal`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55553) — Toggle the state of the window as modal.
- [`ui\window\SDL_SetWindowMouseGrab`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55566) — Set a window's mouse grab mode.
- [`ui\window\SDL_SetWindowParent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55605) — Set the window as a child of a parent window.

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

- [`ui\window\SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45641) — Get the currently active EGL display.
- [`ui\window\SDL_GetCurrentDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46896) — Get information about the current display mode.
- [`ui\window\SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46908) — Get the orientation of a display.
- [`ui\window\SDL_GetDesktopDisplayMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47052) — Get information about the desktop's display mode.
- [`ui\window\SDL_GetDisplayBounds`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47076) — Get the desktop area represented by a display.
- [`ui\window\SDL_GetDisplayContentScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47089) — Get the content scale of a display.
- [`ui\window\SDL_GetDisplayForPoint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47101) — Get the display containing a point.
- [`ui\window\SDL_GetDisplayForRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47113) — Get the display primarily containing a rect.
- [`ui\window\SDL_GetDisplayForWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47125) — Get the display associated with a window.
- [`ui\window\SDL_GetDisplayName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47137) — Get the name of a display in UTF-8 encoding.
- [`ui\window\SDL_GetDisplayProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47149) — Get the properties associated with a display.
- [`ui\window\SDL_GetDisplayUsableBounds`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47161) — Get the usable desktop area represented by a display, in screen coordinates.
- [`ui\window\SDL_GetDisplays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47174) — Get a list of currently connected displays.
- [`ui\window\SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47274) — Get a list of fullscreen display modes available on a display.
- [`ui\window\SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48757) — Get the orientation of a display when it is unrotated.
- [`ui\window\SDL_GetPrimaryDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49045)
- [`ui\window\SDL_GetWindowAspectRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50378) — Get the aspect ratio of a window's client area.
- [`ui\window\SDL_GetWindowBordersSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50392) — Get the size of a window's borders (decorations) around the client area.
- [`ui\window\SDL_GetWindowDisplayScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50408) — Get the content display scale relative to a window's pixel size.
- [`ui\window\SDL_GetWindowFullscreenMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50456) — Query the display mode to use when a window is visible at fullscreen.
- [`ui\window\SDL_GetWindowMaximumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50505) — Get the maximum size of a window's client area.
- [`ui\window\SDL_GetWindowMinimumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50519) — Get the minimum size of a window's client area.
- [`ui\window\SDL_GetWindowPixelDensity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50581) — Get the pixel density of a window.
- [`ui\window\SDL_GetWindowPixelFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50593) — Get the pixel format associated with the window.
- [`ui\window\SDL_GetWindowPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50605) — Get the position of a window.
- [`ui\window\SDL_GetWindowSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50680) — Get the size of a window's client area.
- [`ui\window\SDL_GetWindowSizeInPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50694) — Get the size of a window's client area, in pixels.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose position and dimensions are set. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Input position, size and size limits in window coordinates. X/y also accept SDL_WINDOWPOS_CENTERED and SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Width-to-height ratio limits; 0 removes the corresponding limit. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Flags for borders, resizing and fullscreen. Mode selects the display’s fullscreen mode; NULL uses the desktop mode. |

- [`ui\window\SDL_SetWindowAspectRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55406) — Request that the aspect ratio of a window's client area be set.
- [`ui\window\SDL_SetWindowBordered`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55420) — Set the border state of a window.
- [`ui\window\SDL_SetWindowFullscreen`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55459) — Request that the window's fullscreen state be changed.
- [`ui\window\SDL_SetWindowFullscreenMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55472) — Set the display mode to use when a window is visible and fullscreen.
- [`ui\window\SDL_SetWindowMaximumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55525) — Set the maximum size of a window's client area.
- [`ui\window\SDL_SetWindowMinimumSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55539) — Set the minimum size of a window's client area.
- [`ui\window\SDL_SetWindowPosition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55618) — Request that the window's position be set.
- [`ui\window\SDL_SetWindowResizable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55671) — Set the user-resizable state of a window.
- [`ui\window\SDL_SetWindowSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55697) — Request that the size of a window's client area be set.

<a id="purpose-properties"></a>
## Properties, title and decoration

Properties change the title, constraints and appearance of an existing window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose flags, title, opacity, progress or surface is queried. GetSystemTheme takes no arguments. |
| `vsync` | The output surface vertical-sync interval. |

- [`ui\window\SDL_EGL_GetWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45664) — Get the EGL surface associated with the window.
- [`ui\window\SDL_GetSystemTheme`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49981) — Get the current system theme.
- [`ui\window\SDL_GetWindowFlags`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50420) — Get the window flags.
- [`ui\window\SDL_GetWindowOpacity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50557) — Get the opacity of a window.
- [`ui\window\SDL_GetWindowProgressState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50619) — Get the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_GetWindowProgressValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50631) — Get the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_GetWindowProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50643) — Get the properties associated with a window.
- [`ui\window\SDL_GetWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50708) — Get the SDL surface associated with the window.
- [`ui\window\SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50720) — Get VSync for the window surface.
- [`ui\window\SDL_GetWindowTitle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50733) — Get the title of a window.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `icon`, `shape`, `title` | The window and its new title, icon image or shape. Shape = NULL removes the assigned shape. |
| `opacity` | Opacity from 0 for fully transparent to 1 for opaque. |
| `state`, `value` | SDL_ProgressState selects the system task-progress state; value supplies progress from 0 to 1. |
| `vsync` | The surface vertical-sync interval: 0 disables waiting; 1 updates each refresh cycle. |

- [`ui\window\SDL_SetWindowIcon`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55499) — Set the icon for a window.
- [`ui\window\SDL_SetWindowOpacity`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55592) — Set the opacity for a window.
- [`ui\window\SDL_SetWindowProgressState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55632) — Sets the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_SetWindowProgressValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55645) — Sets the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_SetWindowShape`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55684) — Set the shape of a transparent window.
- [`ui\window\SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55711) — Toggle VSync for the window surface.
- [`ui\window\SDL_SetWindowTitle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55724) — Set the title of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose software surface is updated or checked. |
| `rects`, `numrects` | The input array of numrects changed surface rectangles. |

- [`ui\window\SDL_UpdateWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56576) — Copy the window surface to the screen.
- [`ui\window\SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56588) — Copy areas of the window surface to the screen.
- [`ui\window\SDL_WindowHasSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56942)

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

- [`ui\window\SDL_DisableScreenSaver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45487) — Prevent the screen from being blanked by a screen saver.
- [`ui\window\SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45676) — Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.
- [`ui\window\SDL_EnableScreenSaver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45691) — Allow the screen to be blanked by a screen saver.
- [`ui\window\SDL_GL_SetAttribute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46083) — Set an OpenGL window attribute before window creation.
- [`ui\window\SDL_GL_SetSwapInterval`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46096) — Set the swap interval for the current OpenGL context.
- [`ui\window\SDL_ScreenSaverEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53887) — Check whether the screensaver is currently enabled.
- [`ui\window\SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55393)
- [`ui\window\SDL_SetWindowFillDocument`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55433) — Set the window to fill the current document space (Emscripten only).
- [`ui\window\SDL_SetWindowHitTest`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55485) — Provide a callback that decides if a window region has special properties.
- [`ui\window\SDL_SetWindowMouseRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55579) — Confines the cursor to the specified area of a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `proc` | The OpenGL/EGL function name whose address is requested. |
| `attr`, `value`, `interval` | GetAttribute writes the selected attr value through value; GetSwapInterval writes the swap interval through interval. |
| `index`, `id`, `window` | Index selects a video driver; id is an SDL_WindowID used to find a window. Window selects the target for other queries. |
| `size`, `rect`, `count` | ICCProfile writes the returned profile’s byte length through size. SafeArea fills rect; GetWindows writes the window count through count. |

- [`ui\window\SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45630) — Get the currently active EGL config.
- [`ui\window\SDL_EGL_GetProcAddress`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45652) — Get an EGL library function by name.
- [`ui\window\SDL_GL_GetAttribute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45999) — Get the actual value for an attribute from the current context.
- [`ui\window\SDL_GL_GetCurrentContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46012) — Get the currently active OpenGL context.
- [`ui\window\SDL_GL_GetCurrentWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46023) — Get the currently active OpenGL window.
- [`ui\window\SDL_GL_GetProcAddress`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46034) — Get an OpenGL function by name.
- [`ui\window\SDL_GL_GetSwapInterval`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46046) — Get the swap interval for the current OpenGL context.
- [`ui\window\SDL_GetCurrentVideoDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46957) — Get the name of the currently initialized video driver.
- [`ui\window\SDL_GetNumVideoDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41731) — Get the number of video drivers compiled into SDL.
- [`ui\window\SDL_GetVideoDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50366) — Get the name of a built in video driver.
- [`ui\window\SDL_GetWindowFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50444) — Get a window from a stored ID.
- [`ui\window\SDL_GetWindowICCProfile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50468) — Get the raw ICC profile data for the screen the window is currently on.
- [`ui\window\SDL_GetWindowID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50481) — Get the numeric ID of a window.
- [`ui\window\SDL_GetWindowMouseRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50545) — Get the mouse confinement rectangle of a window.
- [`ui\window\SDL_GetWindowSafeArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50667) — Get the safe area for this window.
- [`ui\window\SDL_GetWindows`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50745) — Get a list of valid windows.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | Window is the target for buffer swapping, synchronization or notification. MakeCurrent binds it to the supplied OpenGL context. |
| `operation` | SDL_FlashOperation selects how to draw attention to the window. |
| `extension`, `path` | Extension is the OpenGL extension name to test; path is the library to load, with NULL selecting the system default. |

- [`ui\window\SDL_FlashWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45852) — Request a window to demand attention from the user.
- [`ui\window\SDL_GL_ExtensionSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45987) — Check if an OpenGL extension is supported for the current context.
- [`ui\window\SDL_GL_LoadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46058) — Dynamically load an OpenGL library.
- [`ui\window\SDL_GL_MakeCurrent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46070) — Set up an OpenGL context for rendering into an OpenGL window.
- [`ui\window\SDL_GL_SwapWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46108) — Update a window with OpenGL rendering.
- [`ui\window\SDL_SyncWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56233) — Block until any pending window state is finalized.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Resets attributes for newly created OpenGL contexts to their defaults.

- [`ui\window\SDL_GL_ResetAttributes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41644) — Reset all previously set OpenGL context attributes to their default values.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Releases the OpenGL library loaded by SDL_GL_LoadLibrary.

- [`ui\window\SDL_GL_UnloadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41649) — Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().

[All operator groups](../operators.en.md)
