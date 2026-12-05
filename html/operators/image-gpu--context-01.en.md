# Devices, contexts and surfaces — 1

Devices, contexts and surfaces — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\SDL_CreateGPUDevice` — Creates a GPU context.
- `image\gpu\SDL_CreateGPUDeviceWithProperties` — Creates a GPU context.
- `image\gpu\SDL_CreateRenderer` — Create a 2D rendering context for a window.
- `image\gpu\SDL_CreateRendererWithProperties` — Create a 2D rendering context for a window, with the specified properties.
- `image\gpu\SDL_CreateWindowAndRenderer` — Create a window and default renderer.
- `image\gpu\SDL_DestroyGPUDevice` — Destroys a GPU context previously returned by SDL_CreateGPUDevice.
- `image\gpu\SDL_DestroyRenderer` — Destroy the rendering context for a window and free all associated textures.
- `image\gpu\SDL_Metal_CreateView` — Create a CAMetalLayer-backed NSView/UIView and attach it to the specified window.
- `image\gpu\SDL_Metal_DestroyView` — Destroy an existing SDL_MetalView object.
- `image\gpu\SDL_ReleaseWindowFromGPUDevice` — Unclaims a window, destroying its swapchain structure.
- `image\gpu\SDL_Vulkan_CreateSurface` — Create a Vulkan rendering surface for a window.
- `image\gpu\SDL_Vulkan_DestroySurface` — Destroy the Vulkan rendering surface of a window.
- `image\gpu\eglCreateContext`
- `image\gpu\eglCreateDRMImageMESA`
- `image\gpu\eglCreateFenceSyncNV`
- `image\gpu\eglCreateImage`
- `image\gpu\eglCreateImageKHR`
- `image\gpu\eglCreateNativeClientBufferANDROID`
- `image\gpu\eglCreatePbufferFromClientBuffer`
- `image\gpu\eglCreatePbufferSurface`
- `image\gpu\eglCreatePixmapSurface`
- `image\gpu\eglCreatePixmapSurfaceHI`
- `image\gpu\eglCreatePlatformPixmapSurface`
- `image\gpu\eglCreatePlatformPixmapSurfaceEXT`
- `image\gpu\eglCreatePlatformWindowSurface`
- `image\gpu\eglCreatePlatformWindowSurfaceEXT`
- `image\gpu\eglCreateStreamAttribKHR`
- `image\gpu\eglCreateStreamFromFileDescriptorKHR`
- `image\gpu\eglCreateStreamKHR`
- `image\gpu\eglCreateStreamProducerSurfaceKHR`
- `image\gpu\eglCreateStreamSyncNV`
- `image\gpu\eglCreateSync`
- `image\gpu\eglCreateSync64KHR`
- `image\gpu\eglCreateSyncKHR`
- `image\gpu\eglCreateWaylandBufferFromImageWL`
- `image\gpu\eglCreateWindowSurface`
- `image\gpu\eglDestroyContext`
- `image\gpu\eglDestroyImage`
- `image\gpu\eglDestroyImageKHR`
- `image\gpu\eglDestroyStreamKHR`
- `image\gpu\eglDestroySurface`
- `image\gpu\eglDestroySync`
- `image\gpu\eglDestroySyncKHR`
- `image\gpu\eglDestroySyncNV`
- `image\gpu\eglInitialize`
- `image\gpu\eglReleaseTexImage`
- `image\gpu\eglReleaseThread`
- `image\gpu\eglStreamConsumerReleaseAttribKHR`
- `image\gpu\eglStreamConsumerReleaseKHR`
- `image\gpu\eglStreamReleaseImageNV`

<a id="family-context-present"></a>
### Surfaces and presentation

- `image\gpu\SDL_AcquireGPUSwapchainTexture` — Acquire a texture to use in presentation.
- `image\gpu\SDL_ClaimWindowForGPUDevice` — Claims a window, creating a swapchain structure for it.
- `image\gpu\SDL_GetGPUSwapchainTextureFormat` — Obtains the texture format of the swapchain for the given window.
- `image\gpu\SDL_GetRenderWindow` — Get the window associated with a renderer.
- `image\gpu\SDL_RenderCoordinatesFromWindow` — Get a point in render coordinates when given a point in window coordinates.
- `image\gpu\SDL_RenderCoordinatesToWindow` — Get a point in window coordinates when given a point in render coordinates.
- `image\gpu\SDL_SetGPUSwapchainParameters` — Changes the swapchain parameters for the given claimed window.
- `image\gpu\SDL_Vulkan_GetPresentationSupport` — Query support for presentation via a given physical device and queue family.
- `image\gpu\SDL_WaitAndAcquireGPUSwapchainTexture` — Blocks the thread until a swapchain texture is available to be acquired, and then acquires it.
- `image\gpu\SDL_WaitForGPUSwapchain` — Blocks the thread until a swapchain texture is available to be acquired.
- `image\gpu\SDL_WindowSupportsGPUPresentMode` — Determines whether a presentation mode is supported by the window.
- `image\gpu\SDL_WindowSupportsGPUSwapchainComposition` — Determines whether a swapchain composition is supported by the window.
- `image\gpu\eglCompositorBindTexWindowEXT`
- `image\gpu\eglCompositorSetWindowAttributesEXT`
- `image\gpu\eglCompositorSetWindowListEXT`
- `image\gpu\eglCompositorSwapPolicyEXT`
- `image\gpu\eglGetCurrentSurface`
- `image\gpu\eglLockSurfaceKHR`
- `image\gpu\eglPresentationTimeANDROID`
- `image\gpu\eglQueryNativeWindowNV`
- `image\gpu\eglQuerySurface`
- `image\gpu\eglQuerySurface64KHR`
- `image\gpu\eglQuerySurfacePointerANGLE`
- `image\gpu\eglSurfaceAttrib`
- `image\gpu\eglSwapBuffers`
- `image\gpu\eglSwapBuffersRegion2NOK`
- `image\gpu\eglSwapBuffersRegionNOK`
- `image\gpu\eglSwapBuffersWithDamageEXT`
- `image\gpu\eglSwapBuffersWithDamageKHR`
- `image\gpu\eglSwapInterval`
- `image\gpu\eglUnlockSurfaceKHR`
- `image\gpu\glWindowPos2d`
- `image\gpu\glWindowPos2dARB`
- `image\gpu\glWindowPos2dMESA`
- `image\gpu\glWindowPos2dv`
- `image\gpu\glWindowPos2dvARB`
- `image\gpu\glWindowPos2dvMESA`
- `image\gpu\glWindowPos2f`
- `image\gpu\glWindowPos2fARB`
- `image\gpu\glWindowPos2fMESA`
- `image\gpu\glWindowPos2fv`
- `image\gpu\glWindowPos2fvARB`
- `image\gpu\glWindowPos2fvMESA`
- `image\gpu\glWindowPos2i`
- `image\gpu\glWindowPos2iARB`
- `image\gpu\glWindowPos2iMESA`
- `image\gpu\glWindowPos2iv`
- `image\gpu\glWindowPos2ivARB`
- `image\gpu\glWindowPos2ivMESA`
- `image\gpu\glWindowPos2s`
- `image\gpu\glWindowPos2sARB`
- `image\gpu\glWindowPos2sMESA`
- `image\gpu\glWindowPos2sv`
- `image\gpu\glWindowPos2svARB`
- `image\gpu\glWindowPos2svMESA`
- `image\gpu\glWindowPos3d`
- `image\gpu\glWindowPos3dARB`
- `image\gpu\glWindowPos3dMESA`
- `image\gpu\glWindowPos3dv`
- `image\gpu\glWindowPos3dvARB`
- `image\gpu\glWindowPos3dvMESA`
- `image\gpu\glWindowPos3f`
- `image\gpu\glWindowPos3fARB`
- `image\gpu\glWindowPos3fMESA`
- `image\gpu\glWindowPos3fv`
- `image\gpu\glWindowPos3fvARB`
- `image\gpu\glWindowPos3fvMESA`
- `image\gpu\glWindowPos3i`
- `image\gpu\glWindowPos3iARB`
- `image\gpu\glWindowPos3iMESA`
- `image\gpu\glWindowPos3iv`
- `image\gpu\glWindowPos3ivARB`
- `image\gpu\glWindowPos3ivMESA`
- `image\gpu\glWindowPos3s`
- `image\gpu\glWindowPos3sARB`
- `image\gpu\glWindowPos3sMESA`
- `image\gpu\glWindowPos3sv`
- `image\gpu\glWindowPos3svARB`
- `image\gpu\glWindowPos3svMESA`
- `image\gpu\glWindowPos4dMESA`
- `image\gpu\glWindowPos4dvMESA`
- `image\gpu\glWindowPos4fMESA`
- `image\gpu\glWindowPos4fvMESA`
- `image\gpu\glWindowPos4iMESA`
- `image\gpu\glWindowPos4ivMESA`
- `image\gpu\glWindowPos4sMESA`
- `image\gpu\glWindowPos4svMESA`
- `image\gpu\glWindowRectanglesEXT`
- `image\gpu\sapp_acquire_swapchain`
- `image\gpu\sapp_android_get_native_window`
- `image\gpu\sapp_d3d11_get_swap_chain`
- `image\gpu\sapp_ios_get_window`
- `image\gpu\sapp_is_fullscreen`
- `image\gpu\sapp_macos_get_window`

<a id="family-context-binding"></a>
### Current contexts and native handles

- `image\gpu\SDL_AddVulkanRenderSemaphores` — Add a set of synchronization semaphores for the current frame.
- `image\gpu\SDL_GetRenderMetalCommandEncoder` — Get the Metal command encoder for the current frame.
- `image\gpu\SDL_GetRenderMetalLayer` — Get the CAMetalLayer associated with the given Metal renderer.
- `image\gpu\SDL_Metal_GetLayer` — Get a pointer to the backing CAMetalLayer for the given view.
- `image\gpu\SDL_Vulkan_GetInstanceExtensions` — Get the Vulkan instance extensions needed for vkCreateInstance.
- `image\gpu\SDL_Vulkan_GetVkGetInstanceProcAddr` — Get the address of the `vkGetInstanceProcAddr` function.
- `image\gpu\SDL_Vulkan_LoadLibrary` — Dynamically load the Vulkan loader library.
- `image\gpu\SDL_Vulkan_UnloadLibrary` — Unload the Vulkan library previously loaded by SDL_Vulkan_LoadLibrary().
- `image\gpu\eglBindAPI`
- `image\gpu\eglBindTexImage`
- `image\gpu\eglBindWaylandDisplayWL`
- `image\gpu\eglChooseConfig`
- `image\gpu\eglClientSignalSyncEXT`
- `image\gpu\eglClientWaitSync`
- `image\gpu\eglClientWaitSyncKHR`
- `image\gpu\eglClientWaitSyncNV`
- `image\gpu\eglCompositorSetContextAttributesEXT`
- `image\gpu\eglCompositorSetContextListEXT`
- `image\gpu\eglCompositorSetSizeEXT`
- `image\gpu\eglCopyBuffers`
- `image\gpu\eglDebugMessageControlKHR`
- `image\gpu\eglDupNativeFenceFDANDROID`
- `image\gpu\eglExportDMABUFImageMESA`
- `image\gpu\eglExportDMABUFImageQueryMESA`
- `image\gpu\eglExportDRMImageMESA`
- `image\gpu\eglFenceNV`
- `image\gpu\eglGetCompositorTimingANDROID`
- `image\gpu\eglGetCompositorTimingSupportedANDROID`
- `image\gpu\eglGetConfigAttrib`
- `image\gpu\eglGetConfigs`
- `image\gpu\eglGetCurrentContext`
- `image\gpu\eglGetCurrentDisplay`
- `image\gpu\eglGetDisplay`
- `image\gpu\eglGetDisplayDriverConfig`
- `image\gpu\eglGetDisplayDriverName`
- `image\gpu\eglGetError`
- `image\gpu\eglGetFrameTimestampSupportedANDROID`
- `image\gpu\eglGetFrameTimestampsANDROID`
- `image\gpu\eglGetMscRateANGLE`
- `image\gpu\eglGetNativeClientBufferANDROID`
- `image\gpu\eglGetNextFrameIdANDROID`
- `image\gpu\eglGetOutputLayersEXT`
- `image\gpu\eglGetOutputPortsEXT`
- `image\gpu\eglGetPlatformDisplay`
- `image\gpu\eglGetPlatformDisplayEXT`
- `image\gpu\eglGetProcAddress`
- `image\gpu\eglGetStreamFileDescriptorKHR`
- `image\gpu\eglGetSyncAttrib`
- `image\gpu\eglGetSyncAttribKHR`
- `image\gpu\eglGetSyncAttribNV`
- `image\gpu\eglGetSystemTimeFrequencyNV`
- `image\gpu\eglGetSystemTimeNV`
- `image\gpu\eglLabelObjectKHR`
- `image\gpu\eglMakeCurrent`
- `image\gpu\eglOutputLayerAttribEXT`
- `image\gpu\eglOutputPortAttribEXT`
- `image\gpu\eglPostSubBufferNV`
- `image\gpu\eglQueryAPI`
- `image\gpu\eglQueryContext`
- `image\gpu\eglQueryDebugKHR`
- `image\gpu\eglQueryDeviceAttribEXT`
- `image\gpu\eglQueryDeviceBinaryEXT`
- `image\gpu\eglQueryDeviceStringEXT`
- `image\gpu\eglQueryDevicesEXT`
- `image\gpu\eglQueryDisplayAttribEXT`
- `image\gpu\eglQueryDisplayAttribKHR`
- `image\gpu\eglQueryDisplayAttribNV`
- `image\gpu\eglQueryDmaBufFormatsEXT`
- `image\gpu\eglQueryDmaBufModifiersEXT`
- `image\gpu\eglQueryNativeDisplayNV`
- `image\gpu\eglQueryNativePixmapNV`
- `image\gpu\eglQueryOutputLayerAttribEXT`
- `image\gpu\eglQueryOutputLayerStringEXT`
- `image\gpu\eglQueryOutputPortAttribEXT`
- `image\gpu\eglQueryOutputPortStringEXT`
- `image\gpu\eglQueryStreamAttribKHR`
- `image\gpu\eglQueryStreamConsumerEventNV`
- `image\gpu\eglQueryStreamKHR`
- `image\gpu\eglQueryStreamMetadataNV`
- `image\gpu\eglQueryStreamTimeKHR`
- `image\gpu\eglQueryStreamu64KHR`
- `image\gpu\eglQueryString`
- `image\gpu\eglQuerySupportedCompressionRatesEXT`
- `image\gpu\eglQueryWaylandBufferWL`
- `image\gpu\eglResetStreamNV`
- `image\gpu\eglSetBlobCacheFuncsANDROID`
- `image\gpu\eglSetDamageRegionKHR`
- `image\gpu\eglSetStreamAttribKHR`
- `image\gpu\eglSetStreamMetadataNV`
- `image\gpu\eglSignalSyncKHR`
- `image\gpu\eglSignalSyncNV`
- `image\gpu\eglStreamAcquireImageNV`
- `image\gpu\eglStreamAttribKHR`
- `image\gpu\eglStreamConsumerAcquireAttribKHR`
- `image\gpu\eglStreamConsumerAcquireKHR`
- `image\gpu\eglStreamConsumerGLTextureExternalAttribsNV`
- `image\gpu\eglStreamConsumerGLTextureExternalKHR`
- `image\gpu\eglStreamConsumerOutputEXT`
- `image\gpu\eglStreamFlushNV`
- `image\gpu\eglStreamImageConsumerConnectNV`
- `image\gpu\eglTerminate`
- `image\gpu\eglUnbindWaylandDisplayWL`
- `image\gpu\eglUnsignalSyncEXT`
- `image\gpu\eglWaitClient`
- `image\gpu\eglWaitGL`
- `image\gpu\eglWaitNative`
- `image\gpu\eglWaitSync`
- `image\gpu\eglWaitSyncKHR`
- `image\gpu\sapp_android_get_native_activity`
- `image\gpu\sapp_bind_mouse_cursor_image`
- `image\gpu\sapp_egl_get_context`
- `image\gpu\sapp_egl_get_display`

<a id="family-context-input"></a>
### Cursor and input

- `image\gpu\sapp_get_clipboard_string`
- `image\gpu\sapp_get_dropped_file_path`
- `image\gpu\sapp_get_mouse_cursor`
- `image\gpu\sapp_get_num_dropped_files`
- `image\gpu\sapp_html5_fetch_dropped_file`
- `image\gpu\sapp_html5_get_dropped_file_size`
- `image\gpu\sapp_keyboard_shown`
- `image\gpu\sapp_lock_mouse`
- `image\gpu\sapp_mouse_locked`
- `image\gpu\sapp_mouse_shown`
- `image\gpu\sapp_set_clipboard_string`

<a id="family-context-properties"></a>
### Window settings and capabilities

- `image\gpu\SDL_GPUSupportsProperties` — Checks for GPU runtime support.
- `image\gpu\SDL_GPUSupportsShaderFormats` — Checks for GPU runtime support.
- `image\gpu\SDL_GetGPUDeviceDriver`
- `image\gpu\SDL_GetGPUDeviceProperties` — Get the properties associated with a GPU device.
- `image\gpu\SDL_GetGPURendererDevice`
- `image\gpu\SDL_GetRenderer` — Get the renderer associated with a window.
- `image\gpu\SDL_GetRendererFromTexture` — Get the renderer that created an SDL_Texture.
- `image\gpu\SDL_GetRendererName` — Get the name of a renderer.
- `image\gpu\SDL_GetRendererProperties` — Get the properties associated with a renderer.
- `image\gpu\sapp_cancel_quit`
- `image\gpu\sapp_color_format`
- `image\gpu\sapp_depth_format`
- `image\gpu\sapp_dpi_scale`
- `image\gpu\sapp_get_environment`
- `image\gpu\sapp_gl_get_major_version`
- `image\gpu\sapp_gl_get_minor_version`
- `image\gpu\sapp_height`
- `image\gpu\sapp_heightf`
- `image\gpu\sapp_high_dpi`
- `image\gpu\sapp_isvalid`
- `image\gpu\sapp_query_desc`
- `image\gpu\sapp_quit`
- `image\gpu\sapp_request_quit`
- `image\gpu\sapp_run`
- `image\gpu\sapp_sample_count`

<a id="family-context-events"></a>
### Events and frame timing

- `image\gpu\sapp_consume_event`
- `image\gpu\sapp_frame_count`
- `image\gpu\sapp_frame_duration`
- `image\gpu\sapp_frame_duration_unfiltered`
- `image\gpu\sapp_html5_ask_leave_site`

<a id="family-context-environment"></a>
### Application backend and environment

- `image\gpu\glIglooInterfaceSGIX`
- `image\gpu\lmx_sokol_compiled_backend`
- `image\gpu\sapp_gl_is_gles`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
