# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui\window`.

Create a window with dimensions and properties, then service events and update its state in response to the user. Position, visibility and display mode are separate settings; destroying the window ends the resource lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L17483) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`ui\window\CreatePopupWindow`](../../docs/core_catalog/bindings/ui.lm2#L19592) — Create a child popup window of the specified parent window.
- [`ui\window\CreateWindow`](../../docs/core_catalog/bindings/ui.lm2#L19593) — Create a window with the specified dimensions and flags.
- [`ui\window\CreateWindowWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L19594) — Create a window with the specified properties.
- [`ui\window\GL_CreateContext`](../../docs/core_catalog/bindings/ui.lm2#L19605) — Create an OpenGL context for an OpenGL window, and make it current.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | The window, its surface or the OpenGL context released by the corresponding Destroy function. |
| `displayID`, `w`, `h`, `refresh_rate`, `include_high_density_modes`, `closest` | The nearest-fullscreen-mode query takes a display, dimensions and refresh rate in hertz. The flag includes high-density modes; closest receives the found mode. |

- [`ui\window\DestroyWindow`](../../docs/core_catalog/bindings/ui.lm2#L19595)
- [`ui\window\DestroyWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19596) — Destroy the surface associated with the window.
- [`ui\window\GL_DestroyContext`](../../docs/core_catalog/bindings/ui.lm2#L19606) — Delete an OpenGL context.
- [`ui\window\GetClosestFullscreenDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19620) — Get the closest match to the requested display mode.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

Window selects the window for a keyboard/mouse-grab or parent query. GetGrabbedWindow takes no arguments and returns the grabbed window.

- [`ui\window\GetGrabbedWindow`](../../docs/core_catalog/bindings/ui.lm2#L19635) — Get the window that currently has an input grab enabled.
- [`ui\window\GetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L19649) — Get a window's keyboard grab mode.
- [`ui\window\GetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L19652) — Get a window's mouse grab mode.
- [`ui\window\GetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L19655) — Get parent of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to show, hide, minimize, maximize or raise. |
| `x`, `y` | The input system-menu position in window-client coordinates. |

- [`ui\window\HideWindow`](../../docs/core_catalog/bindings/ui.lm2#L19669)
- [`ui\window\MaximizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L19670) — Request that the window be made as large as possible.
- [`ui\window\MinimizeWindow`](../../docs/core_catalog/bindings/ui.lm2#L19671) — Request that the window be minimized to an iconic representation.
- [`ui\window\RaiseWindow`](../../docs/core_catalog/bindings/ui.lm2#L19672)
- [`ui\window\RestoreWindow`](../../docs/core_catalog/bindings/ui.lm2#L19673) — Request that the size and position of a minimized or maximized window be restored.
- [`ui\window\ShowWindow`](../../docs/core_catalog/bindings/ui.lm2#L19700)
- [`ui\window\ShowWindowSystemMenu`](../../docs/core_catalog/bindings/ui.lm2#L19701) — Display the system-level window menu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window to modify. |
| `focusable`, `grabbed`, `modal` | Enables focusability, input grabbing or window modality. |
| `parent` | The new parent window. |

- [`ui\window\SetWindowFocusable`](../../docs/core_catalog/bindings/ui.lm2#L19679) — Set whether the window may have input focus.
- [`ui\window\SetWindowKeyboardGrab`](../../docs/core_catalog/bindings/ui.lm2#L19684) — Set a window's keyboard grab mode.
- [`ui\window\SetWindowModal`](../../docs/core_catalog/bindings/ui.lm2#L19687) — Toggle the state of the window as modal.
- [`ui\window\SetWindowMouseGrab`](../../docs/core_catalog/bindings/ui.lm2#L19688) — Set a window's mouse grab mode.
- [`ui\window\SetWindowParent`](../../docs/core_catalog/bindings/ui.lm2#L19691) — Set the window as a child of a parent window.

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

- [`ui\window\EGL_GetCurrentDisplay`](../../docs/core_catalog/bindings/ui.lm2#L19599) — Get the currently active EGL display.
- [`ui\window\GetCurrentDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19621) — Get information about the current display mode.
- [`ui\window\GetCurrentDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L19622) — Get the orientation of a display.
- [`ui\window\GetDesktopDisplayMode`](../../docs/core_catalog/bindings/ui.lm2#L19624) — Get information about the desktop's display mode.
- [`ui\window\GetDisplayBounds`](../../docs/core_catalog/bindings/ui.lm2#L19625) — Get the desktop area represented by a display.
- [`ui\window\GetDisplayContentScale`](../../docs/core_catalog/bindings/ui.lm2#L19626) — Get the content scale of a display.
- [`ui\window\GetDisplayForPoint`](../../docs/core_catalog/bindings/ui.lm2#L19627) — Get the display containing a point.
- [`ui\window\GetDisplayForRect`](../../docs/core_catalog/bindings/ui.lm2#L19628) — Get the display primarily containing a rect.
- [`ui\window\GetDisplayForWindow`](../../docs/core_catalog/bindings/ui.lm2#L19629) — Get the display associated with a window.
- [`ui\window\GetDisplayName`](../../docs/core_catalog/bindings/ui.lm2#L19630) — Get the name of a display in UTF-8 encoding.
- [`ui\window\GetDisplayProperties`](../../docs/core_catalog/bindings/ui.lm2#L19631) — Get the properties associated with a display.
- [`ui\window\GetDisplayUsableBounds`](../../docs/core_catalog/bindings/ui.lm2#L19632) — Get the usable desktop area represented by a display, in screen coordinates.
- [`ui\window\GetDisplays`](../../docs/core_catalog/bindings/ui.lm2#L19633) — Get a list of currently connected displays.
- [`ui\window\GetFullscreenDisplayModes`](../../docs/core_catalog/bindings/ui.lm2#L19634) — Get a list of fullscreen display modes available on a display.
- [`ui\window\GetNaturalDisplayOrientation`](../../docs/core_catalog/bindings/ui.lm2#L19636) — Get the orientation of a display when it is unrotated.
- [`ui\window\GetPrimaryDisplay`](../../docs/core_catalog/bindings/ui.lm2#L19638)
- [`ui\window\GetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L19641) — Get the aspect ratio of a window's client area.
- [`ui\window\GetWindowBordersSize`](../../docs/core_catalog/bindings/ui.lm2#L19642) — Get the size of a window's borders (decorations) around the client area.
- [`ui\window\GetWindowDisplayScale`](../../docs/core_catalog/bindings/ui.lm2#L19643) — Get the content display scale relative to a window's pixel size.
- [`ui\window\GetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L19646) — Query the display mode to use when a window is visible at fullscreen.
- [`ui\window\GetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L19650) — Get the maximum size of a window's client area.
- [`ui\window\GetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L19651) — Get the minimum size of a window's client area.
- [`ui\window\GetWindowPixelDensity`](../../docs/core_catalog/bindings/ui.lm2#L19656) — Get the pixel density of a window.
- [`ui\window\GetWindowPixelFormat`](../../docs/core_catalog/bindings/ui.lm2#L19657) — Get the pixel format associated with the window.
- [`ui\window\GetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L19658) — Get the position of a window.
- [`ui\window\GetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L19663) — Get the size of a window's client area.
- [`ui\window\GetWindowSizeInPixels`](../../docs/core_catalog/bindings/ui.lm2#L19664) — Get the size of a window's client area, in pixels.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose position and dimensions are set. |
| `max_w`, `max_h`, `min_w`, `min_h`, `x`, `y`, `w`, `h` | Input position, size and size limits in window coordinates. X/y also accept SDL_WINDOWPOS_CENTERED and SDL_WINDOWPOS_UNDEFINED. |
| `min_aspect`, `max_aspect` | Width-to-height ratio limits; 0 removes the corresponding limit. |
| `bordered`, `fullscreen`, `mode`, `resizable` | Flags for borders, resizing and fullscreen. Mode selects the display’s fullscreen mode; NULL uses the desktop mode. |

- [`ui\window\SetWindowAspectRatio`](../../docs/core_catalog/bindings/ui.lm2#L19676) — Request that the aspect ratio of a window's client area be set.
- [`ui\window\SetWindowBordered`](../../docs/core_catalog/bindings/ui.lm2#L19677) — Set the border state of a window.
- [`ui\window\SetWindowFullscreen`](../../docs/core_catalog/bindings/ui.lm2#L19680) — Request that the window's fullscreen state be changed.
- [`ui\window\SetWindowFullscreenMode`](../../docs/core_catalog/bindings/ui.lm2#L19681) — Set the display mode to use when a window is visible and fullscreen.
- [`ui\window\SetWindowMaximumSize`](../../docs/core_catalog/bindings/ui.lm2#L19685) — Set the maximum size of a window's client area.
- [`ui\window\SetWindowMinimumSize`](../../docs/core_catalog/bindings/ui.lm2#L19686) — Set the minimum size of a window's client area.
- [`ui\window\SetWindowPosition`](../../docs/core_catalog/bindings/ui.lm2#L19692) — Request that the window's position be set.
- [`ui\window\SetWindowResizable`](../../docs/core_catalog/bindings/ui.lm2#L19695) — Set the user-resizable state of a window.
- [`ui\window\SetWindowSize`](../../docs/core_catalog/bindings/ui.lm2#L19697) — Request that the size of a window's client area be set.

<a id="purpose-properties"></a>
## Properties, title and decoration

Properties change the title, constraints and appearance of an existing window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose flags, title, opacity, progress or surface is queried. GetSystemTheme takes no arguments. |
| `vsync` | The output surface vertical-sync interval. |

- [`ui\window\EGL_GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19601) — Get the EGL surface associated with the window.
- [`ui\window\GetSystemTheme`](../../docs/core_catalog/bindings/ui.lm2#L19639) — Get the current system theme.
- [`ui\window\GetWindowFlags`](../../docs/core_catalog/bindings/ui.lm2#L19644) — Get the window flags.
- [`ui\window\GetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L19654) — Get the opacity of a window.
- [`ui\window\GetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L19659) — Get the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\GetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L19660) — Get the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\GetWindowProperties`](../../docs/core_catalog/bindings/ui.lm2#L19661) — Get the properties associated with a window.
- [`ui\window\GetWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19665) — Get the SDL surface associated with the window.
- [`ui\window\GetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L19666) — Get VSync for the window surface.
- [`ui\window\GetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L19667) — Get the title of a window.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `icon`, `shape`, `title` | The window and its new title, icon image or shape. Shape = NULL removes the assigned shape. |
| `opacity` | Opacity from 0 for fully transparent to 1 for opaque. |
| `state`, `value` | SDL_ProgressState selects the system task-progress state; value supplies progress from 0 to 1. |
| `vsync` | The surface vertical-sync interval: 0 disables waiting; 1 updates each refresh cycle. |

- [`ui\window\SetWindowIcon`](../../docs/core_catalog/bindings/ui.lm2#L19683) — Set the icon for a window.
- [`ui\window\SetWindowOpacity`](../../docs/core_catalog/bindings/ui.lm2#L19690) — Set the opacity for a window.
- [`ui\window\SetWindowProgressState`](../../docs/core_catalog/bindings/ui.lm2#L19693) — Sets the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\SetWindowProgressValue`](../../docs/core_catalog/bindings/ui.lm2#L19694) — Sets the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\SetWindowShape`](../../docs/core_catalog/bindings/ui.lm2#L19696) — Set the shape of a transparent window.
- [`ui\window\SetWindowSurfaceVSync`](../../docs/core_catalog/bindings/ui.lm2#L19698) — Toggle VSync for the window surface.
- [`ui\window\SetWindowTitle`](../../docs/core_catalog/bindings/ui.lm2#L19699) — Set the title of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window` | The window whose software surface is updated or checked. |
| `rects`, `numrects` | The input array of numrects changed surface rectangles. |

- [`ui\window\UpdateWindowSurface`](../../docs/core_catalog/bindings/ui.lm2#L19703) — Copy the window surface to the screen.
- [`ui\window\UpdateWindowSurfaceRects`](../../docs/core_catalog/bindings/ui.lm2#L19704) — Copy areas of the window surface to the screen.
- [`ui\window\WindowHasSurface`](../../docs/core_catalog/bindings/ui.lm2#L19705)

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

- [`ui\window\DisableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L19597) — Prevent the screen from being blanked by a screen saver.
- [`ui\window\EGL_SetAttributeCallbacks`](../../docs/core_catalog/bindings/ui.lm2#L19602) — Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.
- [`ui\window\EnableScreenSaver`](../../docs/core_catalog/bindings/ui.lm2#L19603) — Allow the screen to be blanked by a screen saver.
- [`ui\window\GL_SetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L19616) — Set an OpenGL window attribute before window creation.
- [`ui\window\GL_SetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L19617) — Set the swap interval for the current OpenGL context.
- [`ui\window\ScreenSaverEnabled`](../../docs/core_catalog/bindings/ui.lm2#L19674) — Check whether the screensaver is currently enabled.
- [`ui\window\SetWindowAlwaysOnTop`](../../docs/core_catalog/bindings/ui.lm2#L19675)
- [`ui\window\SetWindowFillDocument`](../../docs/core_catalog/bindings/ui.lm2#L19678) — Set the window to fill the current document space (Emscripten only).
- [`ui\window\SetWindowHitTest`](../../docs/core_catalog/bindings/ui.lm2#L19682) — Provide a callback that decides if a window region has special properties.
- [`ui\window\SetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L19689) — Confines the cursor to the specified area of a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `proc` | The OpenGL/EGL function name whose address is requested. |
| `attr`, `value`, `interval` | GetAttribute writes the selected attr value through value; GetSwapInterval writes the swap interval through interval. |
| `index`, `id`, `window` | Index selects a video driver; id is an SDL_WindowID used to find a window. Window selects the target for other queries. |
| `size`, `rect`, `count` | ICCProfile writes the returned profile’s byte length through size. SafeArea fills rect; GetWindows writes the window count through count. |

- [`ui\window\EGL_GetCurrentConfig`](../../docs/core_catalog/bindings/ui.lm2#L19598) — Get the currently active EGL config.
- [`ui\window\EGL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L19600) — Get an EGL library function by name.
- [`ui\window\GL_GetAttribute`](../../docs/core_catalog/bindings/ui.lm2#L19608) — Get the actual value for an attribute from the current context.
- [`ui\window\GL_GetCurrentContext`](../../docs/core_catalog/bindings/ui.lm2#L19609) — Get the currently active OpenGL context.
- [`ui\window\GL_GetCurrentWindow`](../../docs/core_catalog/bindings/ui.lm2#L19610) — Get the currently active OpenGL window.
- [`ui\window\GL_GetProcAddress`](../../docs/core_catalog/bindings/ui.lm2#L19611) — Get an OpenGL function by name.
- [`ui\window\GL_GetSwapInterval`](../../docs/core_catalog/bindings/ui.lm2#L19612) — Get the swap interval for the current OpenGL context.
- [`ui\window\GetCurrentVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L19623) — Get the name of the currently initialized video driver.
- [`ui\window\GetNumVideoDrivers`](../../docs/core_catalog/bindings/ui.lm2#L19637) — Get the number of video drivers compiled into SDL.
- [`ui\window\GetVideoDriver`](../../docs/core_catalog/bindings/ui.lm2#L19640) — Get the name of a built in video driver.
- [`ui\window\GetWindowFromID`](../../docs/core_catalog/bindings/ui.lm2#L19645) — Get a window from a stored ID.
- [`ui\window\GetWindowICCProfile`](../../docs/core_catalog/bindings/ui.lm2#L19647) — Get the raw ICC profile data for the screen the window is currently on.
- [`ui\window\GetWindowID`](../../docs/core_catalog/bindings/ui.lm2#L19648) — Get the numeric ID of a window.
- [`ui\window\GetWindowMouseRect`](../../docs/core_catalog/bindings/ui.lm2#L19653) — Get the mouse confinement rectangle of a window.
- [`ui\window\GetWindowSafeArea`](../../docs/core_catalog/bindings/ui.lm2#L19662) — Get the safe area for this window.
- [`ui\window\GetWindows`](../../docs/core_catalog/bindings/ui.lm2#L19668) — Get a list of valid windows.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `window`, `context` | Window is the target for buffer swapping, synchronization or notification. MakeCurrent binds it to the supplied OpenGL context. |
| `operation` | SDL_FlashOperation selects how to draw attention to the window. |
| `extension`, `path` | Extension is the OpenGL extension name to test; path is the library to load, with NULL selecting the system default. |

- [`ui\window\FlashWindow`](../../docs/core_catalog/bindings/ui.lm2#L19604) — Request a window to demand attention from the user.
- [`ui\window\GL_ExtensionSupported`](../../docs/core_catalog/bindings/ui.lm2#L19607) — Check if an OpenGL extension is supported for the current context.
- [`ui\window\GL_LoadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L19613) — Dynamically load an OpenGL library.
- [`ui\window\GL_MakeCurrent`](../../docs/core_catalog/bindings/ui.lm2#L19614) — Set up an OpenGL context for rendering into an OpenGL window.
- [`ui\window\GL_SwapWindow`](../../docs/core_catalog/bindings/ui.lm2#L19618) — Update a window with OpenGL rendering.
- [`ui\window\SyncWindow`](../../docs/core_catalog/bindings/ui.lm2#L19702) — Block until any pending window state is finalized.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

No arguments. Resets attributes for newly created OpenGL contexts to their defaults.

- [`ui\window\GL_ResetAttributes`](../../docs/core_catalog/bindings/ui.lm2#L19615) — Reset all previously set OpenGL context attributes to their default values.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Releases the OpenGL library loaded by SDL_GL_LoadLibrary.

- [`ui\window\GL_UnloadLibrary`](../../docs/core_catalog/bindings/ui.lm2#L19619) — Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().

[All operator groups](../operators.en.md)
