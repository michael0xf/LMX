# Devices, contexts and surfaces — 1

Devices, contexts and surfaces — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-context"></a>
## Devices, contexts and surfaces

The device selects the graphics backend; contexts and surfaces connect commands to a window or image. Create them, configure frame presentation, then create their dependent graphics resources.

For example, window rendering creates a graphics device, associates the window with it and acquires a swapchain image for the current frame. The recorded frame is then submitted for presentation.

<a id="family-context-lifetime"></a>
### Device and context lifetime

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `ctx`, `share_context`, `config`, `attrib_list`, `props` | Context, resource-sharing context, configuration and creation attributes/properties. |
| `surface`, `pixmap`, `native_pixmap`, `native_window`, `win`, `image`, `view`, `stream`, `sync`, `target` | Output, image or synchronization object to create/release. native_* connects it to a window-system object. |
| `width`, `height`, `title`, `name`, `window_flags`, `format_flags`, `debug_mode`, `major`, `minor` | Window dimensions, title/name, capability flags and requested API version. |
| `allocator`, `buffer`, `buftype`, `file_descriptor`, `condition`, `type` | Allocator, native buffer and its type/descriptor, or condition for a synchronization object. |

- [`image\gpu\SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44650) — Creates a GPU context.
- [`image\gpu\SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44664) — Creates a GPU context.
- [`image\gpu\SDL_CreateRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44867) — Create a 2D rendering context for a window.
- [`image\gpu\SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44880) — Create a 2D rendering context for a window, with the specified properties.
- [`image\gpu\SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45133) — Create a window and default renderer.
- [`image\gpu\SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45282) — Destroys a GPU context previously returned by SDL_CreateGPUDevice.
- [`image\gpu\SDL_DestroyRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45379) — Destroy the rendering context for a window and free all associated textures.
- [`image\gpu\SDL_Metal_CreateView`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51975) — Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window.
- [`image\gpu\SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51987) — Destroy an existing SDL_MetalView object.
- [`image\gpu\SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53050) — Unclaims a window, destroying its swapchain structure.
- [`image\gpu\SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56651) — Create a Vulkan rendering surface for a window.
- [`image\gpu\SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56666) — Destroy the Vulkan rendering surface of a window.
- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59047)
- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59062)
- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59075)
- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59089)
- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59105)
- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59121)
- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59133)
- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59149)
- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59163)
- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59178)
- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59192)
- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59207)
- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59222)
- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59237)
- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59252)
- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59265)
- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59278)
- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59291)
- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59306)
- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59321)
- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59335)
- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59349)
- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59363)
- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59376)
- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59404)
- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59417)
- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59430)
- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59443)
- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59456)
- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59469)
- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59482)
- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59495)
- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59944)
- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60516)
- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60530)
- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60740)
- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60754)
- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60796)

<a id="family-context-present"></a>
### Surfaces and presentation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window`, `dpy`, `instance`, `physicalDevice` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `surface`, `surf`, `external_win_id`, `external_win_ids`, `external_ref_id` | Presentation surface/window and external IDs connecting them to the window system. |
| `command_buffer`, `queueFamilyIndex`, `present_mode`, `swapchain_composition`, `swapchain_texture` | Command buffer, presentation queue, swapchain mode and acquired frame texture. |
| `swapchain_texture_width`, `swapchain_texture_height` | Output dimensions of the acquired swapchain texture. |
| `interval`, `policy`, `mode`, `time` | Presentation sync interval, update policy/mode or requested presentation time. |
| `rects`, `n_rects`, `numRects`, `box`, `x`, `y`, `z`, `w`, `v`, `window_x`, `window_y` | Update regions and count, or surface-placement coordinates in the window system. |
| `attrib_list`, `window_attributes`, `attribute`, `value`, `readdraw`, `count`, `num_entries` | Surface attributes and values; readdraw selects reading/drawing, while count/num_entries bounds a list. |

- [`image\gpu\SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43372) — Acquire a texture to use in presentation.
- [`image\gpu\SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44074) — Claims a window, creating a swapchain structure for it.
- [`image\gpu\SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47371) — Obtains the texture format of the swapchain for the given window.
- [`image\gpu\SDL_GetRenderWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49534) — Get the window associated with a renderer.
- [`image\gpu\SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53213) — Get a point in render coordinates when given a point in window coordinates.
- [`image\gpu\SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53229) — Get a point in window coordinates when given a point in render coordinates.
- [`image\gpu\SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54425) — Changes the swapchain parameters for the given claimed window.
- [`image\gpu\SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56692) — Query support for presentation via a given physical device and queue family.
- [`image\gpu\SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56729) — Blocks the thread until a swapchain texture is available to be acquired, and then acquires it.
- [`image\gpu\SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56838) — Blocks the thread until a swapchain texture is available to be acquired.
- [`image\gpu\SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56954) — Determines whether a presentation mode is supported by the window.
- [`image\gpu\SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56968) — Determines whether a swapchain composition is supported by the window.
- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58939)
- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58992)
- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59006)
- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59020)
- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59662)
- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59973)
- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60049)
- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60260)
- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60456)
- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60471)
- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60486)
- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60811)
- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60826)
- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60839)
- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60854)
- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60869)
- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60884)
- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60899)
- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60937)
- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106178)
- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106191)
- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106204)
- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106217)
- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106229)
- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106241)
- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106253)
- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106266)
- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106279)
- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106292)
- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106304)
- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106316)
- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106328)
- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106341)
- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106354)
- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106367)
- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106379)
- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106391)
- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106403)
- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106416)
- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106429)
- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106442)
- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106454)
- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106466)
- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106478)
- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106492)
- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106506)
- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106520)
- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106532)
- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106544)
- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106556)
- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106570)
- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106584)
- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106598)
- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106610)
- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106622)
- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106634)
- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106648)
- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106662)
- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106676)
- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106688)
- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106700)
- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106712)
- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106726)
- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106740)
- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106754)
- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106766)
- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106778)
- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106790)
- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106805)
- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106817)
- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106832)
- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106844)
- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106859)
- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106871)
- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106886)
- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106898)
- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4041)
- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4063)
- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4120)
- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4366)
- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4377)
- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4422)

<a id="family-context-binding"></a>
### Current contexts and native handles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `dpy`, `display` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `ctx`, `draw`, `read`, `surface`, `surf`, `pixmap`, `native_display`, `config`, `configs`, `config_size`, `num_config` | Context and read/draw surfaces; config/configs is one configuration or an output array with capacity and returned count. |
| `api`, `platform`, `attrib_list`, `context_attributes`, `attribute`, `desc` | Selected API/platform and context or native-query attributes. |
| `image`, `pImage`, `view`, `buffer`, `handle`, `object`, `objectType`, `name`, `names`, `target` | Native resource, type and name; pImage receives an image. |
| `devices`, `max_devices`, `num_devices`, `layers`, `max_layers`, `num_layers`, `ports`, `max_ports`, `num_ports` | Output arrays of devices, layers or ports, their capacities and returned counts. |
| `formats`, `max_formats`, `num_formats`, `modifiers`, `max_modifiers`, `num_modifiers`, `fourcc`, `external_only` | Supported formats and storage modifiers. Arrays have capacities/counts; external_only reports restriction to external images. |
| `fds`, `num_planes`, `strides`, `offsets`, `stride`, `offset`, `width`, `height` | Image-plane descriptors, count, row strides/offsets in bytes and image dimensions. |
| `rates`, `rate_size`, `num_rates`, `numerator`, `denominator` | Refresh rates: an array with capacity/count, or numerator/denominator fraction. |
| `frameId`, `timestamp`, `timestamps`, `numTimestamps`, `timeout` | Frame ID, requested timestamps and wait limit. The selected EGL method defines timeout units. |
| `sync`, `stream`, `wait_semaphore`, `signal_semaphore`, `wait_stage_mask` | Sync object/stream and wait/signal semaphores; the mask selects GPU stages waiting on the semaphore. |
| `external_ref_id`, `external_ref_ids`, `external_win_id`, `display_id` | External window-system resource IDs. |
| `get`, `set`, `callback`, `data`, `event`, `flags`, `mode`, `engine`, `aux` | Integration callbacks, application data/event and selected interchange flags/mode. |
| `cursor`, `procname`, `path`, `label`, `layer`, `port`, `format`, `value`, `values`, `size`, `max_size`, `count`, `n`, `num_entries`, `n_rects`, `rects`, `x`, `y` | Cursor, native function/object name or path; property queries take a selector and output storage, and lists include capacity/count. |

- [`image\gpu\SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43519) — Add a set of synchronization semaphores for the current frame.
- [`image\gpu\SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49417) — Get the Metal command encoder for the current frame.
- [`image\gpu\SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49429) — Get the CAMetalLayer associated with the given Metal renderer.
- [`image\gpu\SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51999) — Get a pointer to the backing CAMetalLayer for the given view.
- [`image\gpu\SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56680) — Get the Vulkan instance extensions needed for vkCreateInstance.
- [`image\gpu\SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56706) — Get the address of the `vkGetInstanceProcAddr` function.
- [`image\gpu\SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56717) — Dynamically load the Vulkan loader library.
- [`image\gpu\SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41889) — Unload the Vulkan library previously loaded by SDL_Vulkan_LoadLibrary().
- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58826)
- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58838)
- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58852)
- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58865)
- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58881)
- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58895)
- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58910)
- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58925)
- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58951)
- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58965)
- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58978)
- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59033)
- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59391)
- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59507)
- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59520)
- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59536)
- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59552)
- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59568)
- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59580)
- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59596)
- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59610)
- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59625)
- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59640)
- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59651)
- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59674)
- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59686)
- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59698)
- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59710)
- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59721)
- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59735)
- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59752)
- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59767)
- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59779)
- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59793)
- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59809)
- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59825)
- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59839)
- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59853)
- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59865)
- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59878)
- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59893)
- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59908)
- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59922)
- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59933)
- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59958)
- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L59987)
- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60002)
- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60017)
- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60032)
- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60063)
- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60074)
- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60089)
- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60102)
- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60116)
- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60132)
- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60145)
- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60159)
- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60173)
- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60187)
- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60201)
- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60216)
- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60233)
- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60246)
- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60274)
- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60289)
- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60303)
- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60318)
- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60332)
- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60347)
- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60363)
- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60378)
- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60396)
- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60411)
- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60426)
- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60439)
- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60501)
- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60541)
- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60554)
- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60568)
- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60583)
- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60598)
- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60615)
- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60629)
- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60642)
- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60657)
- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60672)
- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60686)
- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60699)
- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60713)
- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60726)
- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60767)
- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60780)
- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60912)
- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60924)
- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60950)
- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60964)
- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60975)
- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60986)
- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L60998)
- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61012)
- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4052)
- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4074)
- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4153)
- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4164)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Touch index in the current event. |
| `lock` | Cursor lock, visibility and selected shape. |
| `request`, `str` | Dropped-file access request or clipboard text. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4208)
- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4219)
- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4242)
- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4253)
- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4342)
- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4354)
- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4399)
- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4410)
- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4433)
- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4444)
- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4511)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `desc`, `props` | Application/window settings, property object and window-icon description. |
| `format_flags`, `texture`, `name` | GPU format flags, texture or requested capability/driver name. |

- [`image\gpu\SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46120) — Checks for GPU runtime support.
- [`image\gpu\SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46132) — Checks for GPU runtime support.
- [`image\gpu\SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47311)
- [`image\gpu\SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47323) — Get the properties associated with a GPU device.
- [`image\gpu\SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47347)
- [`image\gpu\SDL_GetRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49546) — Get the renderer associated with a window.
- [`image\gpu\SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49558) — Get the renderer that created an SDL_Texture.
- [`image\gpu\SDL_GetRendererName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49570) — Get the name of a renderer.
- [`image\gpu\SDL_GetRendererProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49582) — Get the properties associated with a renderer.
- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4087)
- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4098)
- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4131)
- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4142)
- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4231)
- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4264)
- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4275)
- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4297)
- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4308)
- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4319)
- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4388)
- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4455)
- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4466)
- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4477)
- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4488)
- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4500)

<a id="family-context-events"></a>
### Events and frame timing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ask` | Whether closing the application window/tab should request confirmation. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4109)
- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4175)
- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4186)
- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4197)
- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4330)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `params` | igloo extension selector and data; pname determines the params layout. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L79998)
- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4030)
- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4286)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
