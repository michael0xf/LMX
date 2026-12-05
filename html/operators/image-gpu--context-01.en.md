# Devices, contexts and surfaces — 1

Devices, contexts and surfaces — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L5963) — Creates a GPU context.
- [`image\gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L25810) — Creates a GPU context.
- [`image\gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L29077) — Create a 2D rendering context for a window.
- [`image\gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L25815) — Create a 2D rendering context for a window, with the specified properties.
- [`image\gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L7338) — Create a window and default renderer.
- [`image\gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27219) — Destroys a GPU context previously returned by SDL_CreateGPUDevice.
- [`image\gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L27806) — Destroy the rendering context for a window and free all associated textures.
- [`image\gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L29066) — Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window.
- [`image\gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L26479) — Destroy an existing SDL_MetalView object.
- [`image\gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27438) — Unclaims a window, destroying its swapchain structure.
- [`image\gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L7610) — Create a Vulkan rendering surface for a window.
- [`image\gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L6608) — Destroy the Vulkan rendering surface of a window.
- [`image\gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L6260)
- [`image\gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6754)
- [`image\gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L7125)
- [`image\gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L6694)
- [`image\gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L6699)
- [`image\gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L26805)
- [`image\gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L7070)
- [`image\gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L6485)
- [`image\gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L6247)
- [`image\gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L6497)
- [`image\gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L6098)
- [`image\gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L6103)
- [`image\gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L6116)
- [`image\gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L6121)
- [`image\gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6759)
- [`image\gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L5975)
- [`image\gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L6764)
- [`image\gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L6273)
- [`image\gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L6679)
- [`image\gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L7137)
- [`image\gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L7142)
- [`image\gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L7147)
- [`image\gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L25120)
- [`image\gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L6286)
- [`image\gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L25096)
- [`image\gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L25125)
- [`image\gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L25130)
- [`image\gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L25213)
- [`image\gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L25279)
- [`image\gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L25393)
- [`image\gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25398)
- [`image\gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L26344)
- [`image\gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L6922)
- [`image\gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L25319)
- [`image\gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L24572)
- [`image\gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6531)
- [`image\gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L25238)
- [`image\gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L25256)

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

- [`image\gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L26986) — Acquire a texture to use in presentation.
- [`image\gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L27423) — Claims a window, creating a swapchain structure for it.
- [`image\gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L27433) — Obtains the texture format of the swapchain for the given window.
- [`image\gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L27836) — Get the window associated with a renderer.
- [`image\gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L7267) — Get a point in render coordinates when given a point in window coordinates.
- [`image\gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L7281) — Get a point in window coordinates when given a point in render coordinates.
- [`image\gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L8153) — Changes the swapchain parameters for the given claimed window.
- [`image\gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L25680) — Query support for presentation via a given physical device and queue family.
- [`image\gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L26991) — Blocks the thread until a swapchain texture is available to be acquired, and then acquires it.
- [`image\gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L27443) — Blocks the thread until a swapchain texture is available to be acquired.
- [`image\gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L7964) — Determines whether a presentation mode is supported by the window.
- [`image\gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L7976) — Determines whether a swapchain composition is supported by the window.
- [`image\gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L25458)
- [`image\gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L6909)
- [`image\gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L6897)
- [`image\gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L25469)
- [`image\gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L25895)
- [`image\gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L6567)
- [`image\gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L25355)
- [`image\gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L6555)
- [`image\gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L6338)
- [`image\gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L6343)
- [`image\gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L6348)
- [`image\gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L25302)
- [`image\gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L25284)
- [`image\gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L6361)
- [`image\gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L6366)
- [`image\gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L6079)
- [`image\gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L6084)
- [`image\gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L25141)
- [`image\gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L25289)
- [`image\gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L3096)
- [`image\gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L3101)
- [`image\gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L3106)
- [`image\gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L28859)
- [`image\gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L28864)
- [`image\gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28869)
- [`image\gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L26613)
- [`image\gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L26618)
- [`image\gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L26623)
- [`image\gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L28874)
- [`image\gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L28879)
- [`image\gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28884)
- [`image\gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L3572)
- [`image\gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L3577)
- [`image\gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L3582)
- [`image\gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L28889)
- [`image\gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L28894)
- [`image\gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28899)
- [`image\gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L26628)
- [`image\gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L26633)
- [`image\gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L26638)
- [`image\gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L28904)
- [`image\gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L28909)
- [`image\gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L28914)
- [`image\gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L3138)
- [`image\gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L3143)
- [`image\gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L3148)
- [`image\gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L28919)
- [`image\gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L28924)
- [`image\gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28929)
- [`image\gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L26705)
- [`image\gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L26710)
- [`image\gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L26715)
- [`image\gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L28934)
- [`image\gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L28939)
- [`image\gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28944)
- [`image\gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L3627)
- [`image\gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L3632)
- [`image\gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L3637)
- [`image\gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L28949)
- [`image\gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L28954)
- [`image\gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28959)
- [`image\gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L26720)
- [`image\gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L26725)
- [`image\gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L26730)
- [`image\gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L28964)
- [`image\gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L28969)
- [`image\gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L28974)
- [`image\gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L3171)
- [`image\gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L28979)
- [`image\gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L26773)
- [`image\gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L28984)
- [`image\gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L3660)
- [`image\gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L28989)
- [`image\gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L26778)
- [`image\gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L28994)
- [`image\gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L11587)
- [`image\gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L64052)
- [`image\gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L64062)
- [`image\gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L64082)
- [`image\gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L64172)
- [`image\gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L64177)
- [`image\gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L64192)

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

- [`image\gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L7837) — Add a set of synchronization semaphores for the current frame.
- [`image\gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L27821) — Get the Metal command encoder for the current frame.
- [`image\gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L27826) — Get the CAMetalLayer associated with the given Metal renderer.
- [`image\gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L26484) — Get a pointer to the backing CAMetalLayer for the given view.
- [`image\gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L27204) — Get the Vulkan instance extensions needed for vkCreateInstance.
- [`image\gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L24537) — Get the address of the `vkGetInstanceProcAddr` function.
- [`image\gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L27620) — Dynamically load the Vulkan loader library.
- [`image\gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L32743) — Unload the Vulkan library previously loaded by SDL_Vulkan_LoadLibrary().
- [`image\gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L29142)
- [`image\gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L25314)
- [`image\gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L6775)
- [`image\gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L6844)
- [`image\gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L6591)
- [`image\gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L25433)
- [`image\gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25438)
- [`image\gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L26381)
- [`image\gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L6885)
- [`image\gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L7508)
- [`image\gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L25481)
- [`image\gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L25343)
- [`image\gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L5924)
- [`image\gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L25403)
- [`image\gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6415)
- [`image\gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L6429)
- [`image\gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L6443)
- [`image\gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L26349)
- [`image\gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L6220)
- [`image\gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L25331)
- [`image\gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L6234)
- [`image\gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L6829)
- [`image\gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L24542)
- [`image\gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L24547)
- [`image\gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L25065)
- [`image\gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L25075)
- [`image\gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L25080)
- [`image\gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L24552)
- [`image\gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L25367)
- [`image\gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L6031)
- [`image\gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L6147)
- [`image\gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L26815)
- [`image\gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L6579)
- [`image\gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L6858)
- [`image\gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L6872)
- [`image\gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L16888)
- [`image\gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L16893)
- [`image\gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L27640)
- [`image\gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L25218)
- [`image\gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L6379)
- [`image\gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6384)
- [`image\gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L6620)
- [`image\gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L24557)
- [`image\gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L24562)
- [`image\gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L7084)
- [`image\gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L25109)
- [`image\gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L25154)
- [`image\gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L25190)
- [`image\gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L25382)
- [`image\gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L24567)
- [`image\gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L6299)
- [`image\gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L6743)
- [`image\gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6456)
- [`image\gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L6178)
- [`image\gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25055)
- [`image\gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L6934)
- [`image\gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6468)
- [`image\gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6509)
- [`image\gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L6473)
- [`image\gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L6134)
- [`image\gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L6400)
- [`image\gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L6791)
- [`image\gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L6543)
- [`image\gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6312)
- [`image\gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25166)
- [`image\gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L6325)
- [`image\gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L25202)
- [`image\gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6651)
- [`image\gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L6206)
- [`image\gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L6656)
- [`image\gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L6637)
- [`image\gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L6661)
- [`image\gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L6666)
- [`image\gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L25177)
- [`image\gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L6047)
- [`image\gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L6816)
- [`image\gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L25223)
- [`image\gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L6001)
- [`image\gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L6074)
- [`image\gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6713)
- [`image\gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L6163)
- [`image\gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L6731)
- [`image\gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L7000)
- [`image\gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L6061)
- [`image\gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6718)
- [`image\gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L6521)
- [`image\gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L25228)
- [`image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L6526)
- [`image\gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L25233)
- [`image\gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L25268)
- [`image\gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L25243)
- [`image\gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L6192)
- [`image\gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L25085)
- [`image\gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L6780)
- [`image\gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L6596)
- [`image\gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L24577)
- [`image\gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L24582)
- [`image\gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L25448)
- [`image\gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L25415)
- [`image\gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L25420)
- [`image\gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L64057)
- [`image\gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L63819)
- [`image\gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L64097)
- [`image\gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L64102)

<a id="family-context-input"></a>
### Cursor and input

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `index` | Touch index in the current event. |
| `lock` | Cursor lock, visibility and selected shape. |
| `request`, `str` | Dropped-file access request or clipboard text. |

- [`image\gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L64122)
- [`image\gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L63238)
- [`image\gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L64132)
- [`image\gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L64137)
- [`image\gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L65646)
- [`image\gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L63243)
- [`image\gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L64187)
- [`image\gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L62754)
- [`image\gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L64197)
- [`image\gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L64202)
- [`image\gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L65737)

<a id="family-context-properties"></a>
### Window settings and capabilities

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `desc`, `props` | Application/window settings, property object and window-icon description. |
| `format_flags`, `texture`, `name` | GPU format flags, texture or requested capability/driver name. |

- [`image\gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L25820) — Checks for GPU runtime support.
- [`image\gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L6802) — Checks for GPU runtime support.
- [`image\gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L27234)
- [`image\gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L27239) — Get the properties associated with a GPU device.
- [`image\gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L27816)
- [`image\gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L29061) — Get the renderer associated with a window.
- [`image\gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L28215) — Get the renderer that created an SDL_Texture.
- [`image\gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L27841) — Get the name of a renderer.
- [`image\gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L27846) — Get the properties associated with a renderer.
- [`image\gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L64067)
- [`image\gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L64072)
- [`image\gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L64087)
- [`image\gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L64092)
- [`image\gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L64127)
- [`image\gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L64142)
- [`image\gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L64147)
- [`image\gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L64157)
- [`image\gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L64162)
- [`image\gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L64167)
- [`image\gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L64182)
- [`image\gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L64207)
- [`image\gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L64212)
- [`image\gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L64217)
- [`image\gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L65383)
- [`image\gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L64222)

<a id="family-context-events"></a>
### Events and frame timing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ask` | Whether closing the application window/tab should request confirmation. |

- [`image\gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L64077)
- [`image\gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L64107)
- [`image\gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L64112)
- [`image\gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L64117)
- [`image\gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L62744)

<a id="family-context-environment"></a>
### Application backend and environment

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `pname`, `params` | igloo extension selector and data; pname determines the params layout. |

- [`image\gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L16135)
- [`image\gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L64047)
- [`image\gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L64152)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
