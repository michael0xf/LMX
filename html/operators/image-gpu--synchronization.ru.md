# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-synchronization"></a>
## Синхронизация GPU

- [`image\gpu\SDL_FlushRenderer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4932) — Отправить отложенные команды и состояние контекста отрисовки на выполнение.
- [`image\gpu\SDL_GetRenderVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5297) — Получить настройку вертикальной синхронизации средства отрисовки.
- [`image\gpu\SDL_QueryGPUFence`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5691) — Проверить состояние объекта синхронизации fence.
- [`image\gpu\SDL_ReleaseGPUFence`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5748) — Освободить fence, полученный через `SDL_SubmitGPUCommandBufferAndAcquireFence`.
- [`image\gpu\SDL_SetRenderVSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5962) — Переключить VSync заданного рендерера.
- [`image\gpu\SDL_SubmitGPUCommandBufferAndAcquireFence`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6048) — Передать буфер команд на выполнение GPU и получить связанный с ним fence.
- [`image\gpu\SDL_WaitForGPUFences`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6148) — Заблокировать поток до срабатывания указанных объектов синхронизации fence.
- [`image\gpu\SDL_WaitForGPUIdle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6149) — Заблокировать поток до завершения всей работы GPU.
- [`image\gpu\glAcquireKeyedMutexWin32EXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6592)
- [`image\gpu\glAsyncCopyBufferSubDataNVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6615)
- [`image\gpu\glAsyncCopyImageSubDataNVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6616)
- [`image\gpu\glBlendBarrierKHR`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6703)
- [`image\gpu\glBlendBarrierNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6704)
- [`image\gpu\glClientWaitSemaphoreui64NVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6801)
- [`image\gpu\glClientWaitSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6802)
- [`image\gpu\glClientWaitSyncAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6803)
- [`image\gpu\glCreateProgressFenceNVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6999)
- [`image\gpu\glCreateSemaphoresNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7003)
- [`image\gpu\glCreateSyncFromCLeventARB`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7010)
- [`image\gpu\glDeleteFencesAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7037)
- [`image\gpu\glDeleteFencesNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7038)
- [`image\gpu\glDeleteSemaphoresEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7063)
- [`image\gpu\glDeleteSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7066)
- [`image\gpu\glDeleteSyncAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7067)
- [`image\gpu\glFenceSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7260)
- [`image\gpu\glFenceSyncAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7261)
- [`image\gpu\glFinish`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7263)
- [`image\gpu\glFinishAsyncSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7264)
- [`image\gpu\glFinishFenceAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7265)
- [`image\gpu\glFinishFenceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7266)
- [`image\gpu\glFinishObjectAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7267)
- [`image\gpu\glFinishTextureSUNX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7268)
- [`image\gpu\glFlush`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7269)
- [`image\gpu\glFlushMappedBufferRange`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7270)
- [`image\gpu\glFlushMappedBufferRangeAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7271)
- [`image\gpu\glFlushMappedBufferRangeEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7272)
- [`image\gpu\glFlushMappedNamedBufferRange`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7273)
- [`image\gpu\glFlushMappedNamedBufferRangeEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7274)
- [`image\gpu\glFlushPixelDataRangeNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7275)
- [`image\gpu\glFlushRasterSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7276)
- [`image\gpu\glFlushStaticDataIBM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7277)
- [`image\gpu\glFlushVertexArrayRangeAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7278)
- [`image\gpu\glFlushVertexArrayRangeNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7279)
- [`image\gpu\glFramebufferFetchBarrierEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7319)
- [`image\gpu\glFramebufferFetchBarrierQCOM`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7320)
- [`image\gpu\glGenFencesAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7363)
- [`image\gpu\glGenFencesNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7364)
- [`image\gpu\glGenSemaphoresEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7384)
- [`image\gpu\glGetFenceivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7474)
- [`image\gpu\glGetSemaphoreParameterivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7713)
- [`image\gpu\glGetSemaphoreParameterui64vEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7714)
- [`image\gpu\glGetSynciv`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7730)
- [`image\gpu\glGetSyncivAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7731)
- [`image\gpu\glImportSemaphoreFdEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7914)
- [`image\gpu\glImportSemaphoreWin32HandleEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7915)
- [`image\gpu\glImportSemaphoreWin32NameEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7916)
- [`image\gpu\glImportSyncEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7917)
- [`image\gpu\glIsFenceAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7962)
- [`image\gpu\glIsFenceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7963)
- [`image\gpu\glIsSemaphoreEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7989)
- [`image\gpu\glIsSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7992)
- [`image\gpu\glIsSyncAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L7993)
- [`image\gpu\glMemoryBarrier`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8127)
- [`image\gpu\glMemoryBarrierByRegion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8128)
- [`image\gpu\glMemoryBarrierEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8129)
- [`image\gpu\glMulticastBarrierNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8291)
- [`image\gpu\glMulticastWaitSyncNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8304)
- [`image\gpu\glPollAsyncSGIX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8469)
- [`image\gpu\glReleaseKeyedMutexWin32EXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8748)
- [`image\gpu\glSemaphoreParameterivNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8875)
- [`image\gpu\glSemaphoreParameterui64vEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8876)
- [`image\gpu\glSetFenceAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8879)
- [`image\gpu\glSetFenceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8880)
- [`image\gpu\glSignalSemaphoreEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8901)
- [`image\gpu\glSignalSemaphoreui64NVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8902)
- [`image\gpu\glSignalVkFenceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8903)
- [`image\gpu\glSignalVkSemaphoreNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8904)
- [`image\gpu\glSyncTextureINTEL`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8936)
- [`image\gpu\glTestFenceAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8952)
- [`image\gpu\glTestFenceNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L8953)
- [`image\gpu\glTextureBarrier`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9117)
- [`image\gpu\glTextureBarrierNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9118)
- [`image\gpu\glWaitSemaphoreEXT`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9720)
- [`image\gpu\glWaitSemaphoreui64NVX`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9721)
- [`image\gpu\glWaitSync`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9722)
- [`image\gpu\glWaitSyncAPPLE`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9723)
- [`image\gpu\glWaitVkSemaphoreNV`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L9724)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
