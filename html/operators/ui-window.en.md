# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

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

- `ui\window\SDL_CreatePopupWindow` — Create a child popup window of the specified parent window.
- `ui\window\SDL_CreateWindow` — Create a window with the specified dimensions and flags.
- `ui\window\SDL_CreateWindowWithProperties` — Create a window with the specified properties.
- `ui\window\SDL_GL_CreateContext` — Create an OpenGL context for an OpenGL window, and make it current.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\window\SDL_DestroyWindow`
- `ui\window\SDL_DestroyWindowSurface` — Destroy the surface associated with the window.
- `ui\window\SDL_GL_DestroyContext` — Delete an OpenGL context.
- `ui\window\SDL_GetClosestFullscreenDisplayMode` — Get the closest match to the requested display mode.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\window\SDL_GetGrabbedWindow` — Get the window that currently has an input grab enabled.
- `ui\window\SDL_GetWindowKeyboardGrab` — Get a window's keyboard grab mode.
- `ui\window\SDL_GetWindowMouseGrab` — Get a window's mouse grab mode.
- `ui\window\SDL_GetWindowParent` — Get parent of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\window\SDL_HideWindow`
- `ui\window\SDL_MaximizeWindow` — Request that the window be made as large as possible.
- `ui\window\SDL_MinimizeWindow` — Request that the window be minimized to an iconic representation.
- `ui\window\SDL_RaiseWindow`
- `ui\window\SDL_RestoreWindow` — Request that the size and position of a minimized or maximized window be restored.
- `ui\window\SDL_ShowWindow`
- `ui\window\SDL_ShowWindowSystemMenu` — Display the system-level window menu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\window\SDL_SetWindowFocusable` — Set whether the window may have input focus.
- `ui\window\SDL_SetWindowKeyboardGrab` — Set a window's keyboard grab mode.
- `ui\window\SDL_SetWindowModal` — Toggle the state of the window as modal.
- `ui\window\SDL_SetWindowMouseGrab` — Set a window's mouse grab mode.
- `ui\window\SDL_SetWindowParent` — Set the window as a child of a parent window.

<a id="purpose-geometry"></a>
## Size, position and display

Size, position and display mode change independently and can produce window events.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\window\SDL_EGL_GetCurrentDisplay` — Get the currently active EGL display.
- `ui\window\SDL_GetCurrentDisplayMode` — Get information about the current display mode.
- `ui\window\SDL_GetCurrentDisplayOrientation` — Get the orientation of a display.
- `ui\window\SDL_GetDesktopDisplayMode` — Get information about the desktop's display mode.
- `ui\window\SDL_GetDisplayBounds` — Get the desktop area represented by a display.
- `ui\window\SDL_GetDisplayContentScale` — Get the content scale of a display.
- `ui\window\SDL_GetDisplayForPoint` — Get the display containing a point.
- `ui\window\SDL_GetDisplayForRect` — Get the display primarily containing a rect.
- `ui\window\SDL_GetDisplayForWindow` — Get the display associated with a window.
- `ui\window\SDL_GetDisplayName` — Get the name of a display in UTF-8 encoding.
- `ui\window\SDL_GetDisplayProperties` — Get the properties associated with a display.
- `ui\window\SDL_GetDisplayUsableBounds` — Get the usable desktop area represented by a display, in screen coordinates.
- `ui\window\SDL_GetDisplays` — Get a list of currently connected displays.
- `ui\window\SDL_GetFullscreenDisplayModes` — Get a list of fullscreen display modes available on a display.
- `ui\window\SDL_GetNaturalDisplayOrientation` — Get the orientation of a display when it is unrotated.
- `ui\window\SDL_GetPrimaryDisplay`
- `ui\window\SDL_GetWindowAspectRatio` — Get the aspect ratio of a window's client area.
- `ui\window\SDL_GetWindowBordersSize` — Get the size of a window's borders (decorations) around the client area.
- `ui\window\SDL_GetWindowDisplayScale` — Get the content display scale relative to a window's pixel size.
- `ui\window\SDL_GetWindowFullscreenMode` — Query the display mode to use when a window is visible at fullscreen.
- `ui\window\SDL_GetWindowMaximumSize` — Get the maximum size of a window's client area.
- `ui\window\SDL_GetWindowMinimumSize` — Get the minimum size of a window's client area.
- `ui\window\SDL_GetWindowPixelDensity` — Get the pixel density of a window.
- `ui\window\SDL_GetWindowPixelFormat` — Get the pixel format associated with the window.
- `ui\window\SDL_GetWindowPosition` — Get the position of a window.
- `ui\window\SDL_GetWindowSize` — Get the size of a window's client area.
- `ui\window\SDL_GetWindowSizeInPixels` — Get the size of a window's client area, in pixels.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\window\SDL_SetWindowAspectRatio` — Request that the aspect ratio of a window's client area be set.
- `ui\window\SDL_SetWindowBordered` — Set the border state of a window.
- `ui\window\SDL_SetWindowFullscreen` — Request that the window's fullscreen state be changed.
- `ui\window\SDL_SetWindowFullscreenMode` — Set the display mode to use when a window is visible and fullscreen.
- `ui\window\SDL_SetWindowMaximumSize` — Set the maximum size of a window's client area.
- `ui\window\SDL_SetWindowMinimumSize` — Set the minimum size of a window's client area.
- `ui\window\SDL_SetWindowPosition` — Request that the window's position be set.
- `ui\window\SDL_SetWindowResizable` — Set the user-resizable state of a window.
- `ui\window\SDL_SetWindowSize` — Request that the size of a window's client area be set.

<a id="purpose-properties"></a>
## Properties, title and decoration

Properties change the title, constraints and appearance of an existing window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\window\SDL_EGL_GetWindowSurface` — Get the EGL surface associated with the window.
- `ui\window\SDL_GetSystemTheme` — Get the current system theme.
- `ui\window\SDL_GetWindowFlags` — Get the window flags.
- `ui\window\SDL_GetWindowOpacity` — Get the opacity of a window.
- `ui\window\SDL_GetWindowProgressState` — Get the state of the progress bar for the given window’s taskbar icon.
- `ui\window\SDL_GetWindowProgressValue` — Get the value of the progress bar for the given window’s taskbar icon.
- `ui\window\SDL_GetWindowProperties` — Get the properties associated with a window.
- `ui\window\SDL_GetWindowSurface` — Get the SDL surface associated with the window.
- `ui\window\SDL_GetWindowSurfaceVSync` — Get VSync for the window surface.
- `ui\window\SDL_GetWindowTitle` — Get the title of a window.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\window\SDL_SetWindowIcon` — Set the icon for a window.
- `ui\window\SDL_SetWindowOpacity` — Set the opacity for a window.
- `ui\window\SDL_SetWindowProgressState` — Sets the state of the progress bar for the given window’s taskbar icon.
- `ui\window\SDL_SetWindowProgressValue` — Sets the value of the progress bar for the given window’s taskbar icon.
- `ui\window\SDL_SetWindowShape` — Set the shape of a transparent window.
- `ui\window\SDL_SetWindowSurfaceVSync` — Toggle VSync for the window surface.
- `ui\window\SDL_SetWindowTitle` — Set the title of a window.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\window\SDL_UpdateWindowSurface` — Copy the window surface to the screen.
- `ui\window\SDL_UpdateWindowSurfaceRects` — Copy areas of the window surface to the screen.
- `ui\window\SDL_WindowHasSurface`

<a id="purpose-events"></a>
## Events and platform environment

Events connect a window with input and platform-state changes.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\window\SDL_DisableScreenSaver` — Prevent the screen from being blanked by a screen saver.
- `ui\window\SDL_EGL_SetAttributeCallbacks` — Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.
- `ui\window\SDL_EnableScreenSaver` — Allow the screen to be blanked by a screen saver.
- `ui\window\SDL_GL_SetAttribute` — Set an OpenGL window attribute before window creation.
- `ui\window\SDL_GL_SetSwapInterval` — Set the swap interval for the current OpenGL context.
- `ui\window\SDL_ScreenSaverEnabled` — Check whether the screensaver is currently enabled.
- `ui\window\SDL_SetWindowAlwaysOnTop`
- `ui\window\SDL_SetWindowFillDocument` — Set the window to fill the current document space (Emscripten only).
- `ui\window\SDL_SetWindowHitTest` — Provide a callback that decides if a window region has special properties.
- `ui\window\SDL_SetWindowMouseRect` — Confines the cursor to the specified area of a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\window\SDL_EGL_GetCurrentConfig` — Get the currently active EGL config.
- `ui\window\SDL_EGL_GetProcAddress` — Get an EGL library function by name.
- `ui\window\SDL_GL_GetAttribute` — Get the actual value for an attribute from the current context.
- `ui\window\SDL_GL_GetCurrentContext` — Get the currently active OpenGL context.
- `ui\window\SDL_GL_GetCurrentWindow` — Get the currently active OpenGL window.
- `ui\window\SDL_GL_GetProcAddress` — Get an OpenGL function by name.
- `ui\window\SDL_GL_GetSwapInterval` — Get the swap interval for the current OpenGL context.
- `ui\window\SDL_GetCurrentVideoDriver` — Get the name of the currently initialized video driver.
- `ui\window\SDL_GetNumVideoDrivers` — Get the number of video drivers compiled into SDL.
- `ui\window\SDL_GetVideoDriver` — Get the name of a built in video driver.
- `ui\window\SDL_GetWindowFromID` — Get a window from a stored ID.
- `ui\window\SDL_GetWindowICCProfile` — Get the raw ICC profile data for the screen the window is currently on.
- `ui\window\SDL_GetWindowID` — Get the numeric ID of a window.
- `ui\window\SDL_GetWindowMouseRect` — Get the mouse confinement rectangle of a window.
- `ui\window\SDL_GetWindowSafeArea` — Get the safe area for this window.
- `ui\window\SDL_GetWindows` — Get a list of valid windows.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\window\SDL_FlashWindow` — Request a window to demand attention from the user.
- `ui\window\SDL_GL_ExtensionSupported` — Check if an OpenGL extension is supported for the current context.
- `ui\window\SDL_GL_LoadLibrary` — Dynamically load an OpenGL library.
- `ui\window\SDL_GL_MakeCurrent` — Set up an OpenGL context for rendering into an OpenGL window.
- `ui\window\SDL_GL_SwapWindow` — Update a window with OpenGL rendering.
- `ui\window\SDL_SyncWindow` — Block until any pending window state is finalized.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `ui\window\SDL_GL_ResetAttributes` — Reset all previously set OpenGL context attributes to their default values.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\window\SDL_GL_UnloadLibrary` — Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().

[All operator groups](../operators.en.md)
