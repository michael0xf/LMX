# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-context"></a>
## Устройства, контексты и поверхности

Устройство определяет графический backend, а контекст и поверхность связывают команды с окном или изображением. Сначала создайте эти объекты, настройте показ кадров и только затем выделяйте зависимые графические ресурсы.

Например, для вывода в окно создают графическое устройство, связывают с ним окно и получают изображение swapchain для текущего кадра. После записи команд этот кадр передаётся на показ.

<a id="family-context-lifetime"></a>
### Создание и освобождение устройства и контекста

- `image\gpu\SDL_CreateGPUDevice` — Создать контекст GPU.
- `image\gpu\SDL_CreateGPUDeviceWithProperties` — Создать контекст GPU.
- `image\gpu\SDL_CreateRenderer` — Создать контекст двумерной отрисовки окна.
- `image\gpu\SDL_CreateRendererWithProperties` — Создать контекст двумерной отрисовки окна с указанными свойствами.
- `image\gpu\SDL_CreateWindowAndRenderer` — Создать окно и средство отрисовки по умолчанию.
- `image\gpu\SDL_DestroyGPUDevice` — Уничтожить контекст GPU, созданный SDL_CreateGPUDevice.
- `image\gpu\SDL_DestroyRenderer` — Уничтожить контекст отрисовки окна и освободить все связанные текстуры.
- `image\gpu\SDL_Metal_CreateView` — Создать NSView/UIView на основе CAMetalLayer и присоединить к указанному окну.
- `image\gpu\SDL_Metal_DestroyView` — Уничтожить объект SDL_MetalView.
- `image\gpu\SDL_ReleaseWindowFromGPUDevice` — Освободить окно, удалив его swapchain.
- `image\gpu\SDL_Vulkan_CreateSurface` — Создать поверхность отрисовки Vulkan для окна.
- `image\gpu\SDL_Vulkan_DestroySurface` — Уничтожить поверхность отрисовки Vulkan для окна.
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
### Поверхности и показ кадра

- `image\gpu\SDL_AcquireGPUSwapchainTexture` — Получить текстуру для вывода на экран.
- `image\gpu\SDL_ClaimWindowForGPUDevice` — Закрепить окно и создать для него цепочку показа кадров.
- `image\gpu\SDL_GetGPUSwapchainTextureFormat` — Получить формат текстуры цепочки показа для окна.
- `image\gpu\SDL_GetRenderWindow` — Получить окно, связанное со средством отрисовки.
- `image\gpu\SDL_RenderCoordinatesFromWindow` — Преобразовать точку из координат окна в координаты отрисовки.
- `image\gpu\SDL_RenderCoordinatesToWindow` — Преобразовать точку из координат отрисовки в координаты окна.
- `image\gpu\SDL_SetGPUSwapchainParameters` — Изменить параметры цепочки показа для закреплённого окна.
- `image\gpu\SDL_Vulkan_GetPresentationSupport` — Проверить поддержку показа кадров заданным физическим устройством и семейством очередей.
- `image\gpu\SDL_WaitAndAcquireGPUSwapchainTexture` — Заблокировать поток до доступности текстуры цепочки показа и получить эту текстуру.
- `image\gpu\SDL_WaitForGPUSwapchain` — Заблокировать поток до доступности текстуры цепочки показа.
- `image\gpu\SDL_WindowSupportsGPUPresentMode` — Проверить поддержку режима показа кадров окном.
- `image\gpu\SDL_WindowSupportsGPUSwapchainComposition` — Проверить поддержку способа композиции цепочки показа окном.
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
### Текущий контекст и нативные дескрипторы

- `image\gpu\SDL_AddVulkanRenderSemaphores` — Добавить набор семафоров синхронизации для текущего кадра.
- `image\gpu\SDL_GetRenderMetalCommandEncoder` — Получить кодировщик команд Metal для текущего кадра.
- `image\gpu\SDL_GetRenderMetalLayer` — Получить CAMetalLayer, связанный со средством отрисовки Metal.
- `image\gpu\SDL_Metal_GetLayer` — Получить указатель на CAMetalLayer, лежащий в основе указанного представления.
- `image\gpu\SDL_Vulkan_GetInstanceExtensions` — Получить расширения экземпляра Vulkan, необходимые для vkCreateInstance.
- `image\gpu\SDL_Vulkan_GetVkGetInstanceProcAddr` — Получить адрес функции vkGetInstanceProcAddr.
- `image\gpu\SDL_Vulkan_LoadLibrary` — Динамически подключить загрузчик Vulkan.
- `image\gpu\SDL_Vulkan_UnloadLibrary` — Выгрузить библиотеку Vulkan, ранее загруженную через `SDL_Vulkan_LoadLibrary()`.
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
### Курсор и ввод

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
### Параметры окна и возможности

- `image\gpu\SDL_GPUSupportsProperties` — Проверить поддержку среды выполнения GPU.
- `image\gpu\SDL_GPUSupportsShaderFormats` — Проверить поддержку среды выполнения GPU.
- `image\gpu\SDL_GetGPUDeviceDriver`
- `image\gpu\SDL_GetGPUDeviceProperties` — Получить свойства устройства GPU.
- `image\gpu\SDL_GetGPURendererDevice`
- `image\gpu\SDL_GetRenderer` — Получить средство отрисовки, связанное с окном.
- `image\gpu\SDL_GetRendererFromTexture` — Получить средство отрисовки, создавшее SDL_Texture.
- `image\gpu\SDL_GetRendererName` — Получить имя средства отрисовки.
- `image\gpu\SDL_GetRendererProperties` — Получить свойства средства отрисовки.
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
### События и время кадра

- `image\gpu\sapp_consume_event`
- `image\gpu\sapp_frame_count`
- `image\gpu\sapp_frame_duration`
- `image\gpu\sapp_frame_duration_unfiltered`
- `image\gpu\sapp_html5_ask_leave_site`

<a id="family-context-environment"></a>
### Backend и окружение приложения

- `image\gpu\glIglooInterfaceSGIX`
- `image\gpu\lmx_sokol_compiled_backend`
- `image\gpu\sapp_gl_is_gles`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
