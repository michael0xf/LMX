# Windows

Windows — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `ui\window`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Window creation and state](#purpose-lifecycle)
- [Size, position and display](#purpose-geometry)
- [Properties, title and decoration](#purpose-properties)
- [Events and platform environment](#purpose-events)

<a id="purpose-lifecycle"></a>
## Window creation and state

- [`ui\window\SDL_CreatePopupWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4804) — Create a child popup window of the specified parent window.
- [`ui\window\SDL_CreateWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4830) — Create a window with the specified dimensions and flags.
- [`ui\window\SDL_CreateWindowWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4832) — Create a window with the specified properties.
- [`ui\window\SDL_DestroyWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4876)
- [`ui\window\SDL_DestroyWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4877) — Destroy the surface associated with the window.
- [`ui\window\SDL_GL_CreateContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4944) — Create an OpenGL context for an OpenGL window, and make it current.
- [`ui\window\SDL_GL_DestroyContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4946) — Delete an OpenGL context.
- [`ui\window\SDL_GetClosestFullscreenDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5071) — Get the closest match to the requested display mode.
- [`ui\window\SDL_GetGrabbedWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5169) — Get the window that currently has an input grab enabled.
- [`ui\window\SDL_GetWindowKeyboardGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5384) — Get a window's keyboard grab mode.
- [`ui\window\SDL_GetWindowMouseGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5387) — Get a window's mouse grab mode.
- [`ui\window\SDL_GetWindowParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5390) — Get parent of a window.
- [`ui\window\SDL_HideWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5466)
- [`ui\window\SDL_MaximizeWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5613) — Request that the window be made as large as possible.
- [`ui\window\SDL_MinimizeWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5621) — Request that the window be minimized to an iconic representation.
- [`ui\window\SDL_RaiseWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5709)
- [`ui\window\SDL_RestoreWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5832) — Request that the size and position of a minimized or maximized window be restored.
- [`ui\window\SDL_SetWindowFocusable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5995) — Set whether the window may have input focus.
- [`ui\window\SDL_SetWindowKeyboardGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6000) — Set a window's keyboard grab mode.
- [`ui\window\SDL_SetWindowModal`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6003) — Toggle the state of the window as modal.
- [`ui\window\SDL_SetWindowMouseGrab`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6004) — Set a window's mouse grab mode.
- [`ui\window\SDL_SetWindowParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6007) — Set the window as a child of a parent window.
- [`ui\window\SDL_ShowWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6031)
- [`ui\window\SDL_ShowWindowSystemMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6032) — Display the system-level window menu.

<a id="purpose-geometry"></a>
## Size, position and display

- [`ui\window\SDL_EGL_GetCurrentDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4895) — Get the currently active EGL display.
- [`ui\window\SDL_GetCurrentDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5076) — Get information about the current display mode.
- [`ui\window\SDL_GetCurrentDisplayOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5077) — Get the orientation of a display.
- [`ui\window\SDL_GetDesktopDisplayMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5092) — Get information about the desktop's display mode.
- [`ui\window\SDL_GetDisplayBounds`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5094) — Get the desktop area represented by a display.
- [`ui\window\SDL_GetDisplayContentScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5095) — Get the content scale of a display.
- [`ui\window\SDL_GetDisplayForPoint`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5096) — Get the display containing a point.
- [`ui\window\SDL_GetDisplayForRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5097) — Get the display primarily containing a rect.
- [`ui\window\SDL_GetDisplayForWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5098) — Get the display associated with a window.
- [`ui\window\SDL_GetDisplayName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5099) — Get the name of a display in UTF-8 encoding.
- [`ui\window\SDL_GetDisplayProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5101) — Get the properties associated with a display.
- [`ui\window\SDL_GetDisplayUsableBounds`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5102) — Get the usable desktop area represented by a display, in screen coordinates.
- [`ui\window\SDL_GetDisplays`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5103) — Get a list of currently connected displays.
- [`ui\window\SDL_GetFullscreenDisplayModes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5111) — Get a list of fullscreen display modes available on a display.
- [`ui\window\SDL_GetNaturalDisplayOrientation`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5231) — Get the orientation of a display when it is unrotated.
- [`ui\window\SDL_GetPrimaryDisplay`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5262)
- [`ui\window\SDL_GetWindowAspectRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5373) — Get the aspect ratio of a window's client area.
- [`ui\window\SDL_GetWindowBordersSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5374) — Get the size of a window's borders (decorations) around the client area.
- [`ui\window\SDL_GetWindowDisplayScale`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5377) — Get the content display scale relative to a window's pixel size.
- [`ui\window\SDL_GetWindowFullscreenMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5381) — Query the display mode to use when a window is visible at fullscreen.
- [`ui\window\SDL_GetWindowMaximumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5385) — Get the maximum size of a window's client area.
- [`ui\window\SDL_GetWindowMinimumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5386) — Get the minimum size of a window's client area.
- [`ui\window\SDL_GetWindowPixelDensity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5391) — Get the pixel density of a window.
- [`ui\window\SDL_GetWindowPixelFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5392) — Get the pixel format associated with the window.
- [`ui\window\SDL_GetWindowPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5393) — Get the position of a window.
- [`ui\window\SDL_GetWindowSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5399) — Get the size of a window's client area.
- [`ui\window\SDL_GetWindowSizeInPixels`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5400) — Get the size of a window's client area, in pixels.
- [`ui\window\SDL_SetWindowAspectRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5991) — Request that the aspect ratio of a window's client area be set.
- [`ui\window\SDL_SetWindowBordered`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5992) — Set the border state of a window.
- [`ui\window\SDL_SetWindowFullscreen`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5996) — Request that the window's fullscreen state be changed.
- [`ui\window\SDL_SetWindowFullscreenMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5997) — Set the display mode to use when a window is visible and fullscreen.
- [`ui\window\SDL_SetWindowMaximumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6001) — Set the maximum size of a window's client area.
- [`ui\window\SDL_SetWindowMinimumSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6002) — Set the minimum size of a window's client area.
- [`ui\window\SDL_SetWindowPosition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6008) — Request that the window's position be set.
- [`ui\window\SDL_SetWindowResizable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6012) — Set the user-resizable state of a window.
- [`ui\window\SDL_SetWindowSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6014) — Request that the size of a window's client area be set.

<a id="purpose-properties"></a>
## Properties, title and decoration

- [`ui\window\SDL_EGL_GetWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4897) — Get the EGL surface associated with the window.
- [`ui\window\SDL_GetSystemTheme`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5339) — Get the current system theme.
- [`ui\window\SDL_GetWindowFlags`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5378) — Get the window flags.
- [`ui\window\SDL_GetWindowOpacity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5389) — Get the opacity of a window.
- [`ui\window\SDL_GetWindowProgressState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5394) — Get the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_GetWindowProgressValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5395) — Get the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_GetWindowProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5396) — Get the properties associated with a window.
- [`ui\window\SDL_GetWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5401) — Get the SDL surface associated with the window.
- [`ui\window\SDL_GetWindowSurfaceVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5402) — Get VSync for the window surface.
- [`ui\window\SDL_GetWindowTitle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5403) — Get the title of a window.
- [`ui\window\SDL_SetWindowIcon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5999) — Set the icon for a window.
- [`ui\window\SDL_SetWindowOpacity`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6006) — Set the opacity for a window.
- [`ui\window\SDL_SetWindowProgressState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6009) — Sets the state of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_SetWindowProgressValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6010) — Sets the value of the progress bar for the given window’s taskbar icon.
- [`ui\window\SDL_SetWindowShape`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6013) — Set the shape of a transparent window.
- [`ui\window\SDL_SetWindowSurfaceVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6015) — Toggle VSync for the window surface.
- [`ui\window\SDL_SetWindowTitle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6016) — Set the title of a window.
- [`ui\window\SDL_UpdateWindowSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6117) — Copy the window surface to the screen.
- [`ui\window\SDL_UpdateWindowSurfaceRects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6118) — Copy areas of the window surface to the screen.
- [`ui\window\SDL_WindowHasSurface`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6158)

<a id="purpose-events"></a>
## Events and platform environment

- [`ui\window\SDL_DisableScreenSaver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4882) — Prevent the screen from being blanked by a screen saver.
- [`ui\window\SDL_EGL_GetCurrentConfig`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4894) — Get the currently active EGL config.
- [`ui\window\SDL_EGL_GetProcAddress`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4896) — Get an EGL library function by name.
- [`ui\window\SDL_EGL_SetAttributeCallbacks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4898) — Sets the callbacks for defining custom EGLAttrib arrays for EGL initialization.
- [`ui\window\SDL_EnableScreenSaver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4903) — Allow the screen to be blanked by a screen saver.
- [`ui\window\SDL_FlashWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4926) — Request a window to demand attention from the user.
- [`ui\window\SDL_GL_ExtensionSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4947) — Check if an OpenGL extension is supported for the current context.
- [`ui\window\SDL_GL_GetAttribute`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4948) — Get the actual value for an attribute from the current context.
- [`ui\window\SDL_GL_GetCurrentContext`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4949) — Get the currently active OpenGL context.
- [`ui\window\SDL_GL_GetCurrentWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4950) — Get the currently active OpenGL window.
- [`ui\window\SDL_GL_GetProcAddress`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4951) — Get an OpenGL function by name.
- [`ui\window\SDL_GL_GetSwapInterval`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4952) — Get the swap interval for the current OpenGL context.
- [`ui\window\SDL_GL_LoadLibrary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4953) — Dynamically load an OpenGL library.
- [`ui\window\SDL_GL_MakeCurrent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4954) — Set up an OpenGL context for rendering into an OpenGL window.
- [`ui\window\SDL_GL_ResetAttributes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4955) — Reset all previously set OpenGL context attributes to their default values.
- [`ui\window\SDL_GL_SetAttribute`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4956) — Set an OpenGL window attribute before window creation.
- [`ui\window\SDL_GL_SetSwapInterval`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4957) — Set the swap interval for the current OpenGL context.
- [`ui\window\SDL_GL_SwapWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4958) — Update a window with OpenGL rendering.
- [`ui\window\SDL_GL_UnloadLibrary`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4959) — Unload the OpenGL library previously loaded by SDL_GL_LoadLibrary().
- [`ui\window\SDL_GetCurrentVideoDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5081) — Get the name of the currently initialized video driver.
- [`ui\window\SDL_GetNumVideoDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5245) — Get the number of video drivers compiled into SDL.
- [`ui\window\SDL_GetVideoDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5372) — Get the name of a built in video driver.
- [`ui\window\SDL_GetWindowFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5380) — Get a window from a stored ID.
- [`ui\window\SDL_GetWindowICCProfile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5382) — Get the raw ICC profile data for the screen the window is currently on.
- [`ui\window\SDL_GetWindowID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5383) — Get the numeric ID of a window.
- [`ui\window\SDL_GetWindowMouseRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5388) — Get the mouse confinement rectangle of a window.
- [`ui\window\SDL_GetWindowSafeArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5398) — Get the safe area for this window.
- [`ui\window\SDL_GetWindows`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5404) — Get a list of valid windows.
- [`ui\window\SDL_ScreenSaverEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5860) — Check whether the screensaver is currently enabled.
- [`ui\window\SDL_SetWindowAlwaysOnTop`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5990)
- [`ui\window\SDL_SetWindowFillDocument`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5994) — Set the window to fill the current document space (Emscripten only).
- [`ui\window\SDL_SetWindowHitTest`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5998) — Provide a callback that decides if a window region has special properties.
- [`ui\window\SDL_SetWindowMouseRect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6005) — Confines the cursor to the specified area of a window.
- [`ui\window\SDL_SyncWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6067) — Block until any pending window state is finalized.

[All operator groups](../operators.en.md)
