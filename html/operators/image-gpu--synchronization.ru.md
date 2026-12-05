# Синхронизация GPU

Синхронизация GPU — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-synchronization"></a>
## Синхронизация GPU

Отправка команды и завершение её работы происходят в разные моменты. Fence отмечает завершение предшествующей работы; проверка состояния позволяет продолжать другую работу, а ожидание нужно перед чтением зависимого результата.

Например, после SDL_DownloadFromGPUBuffer отправьте командный буфер с получением fence. Читайте выгруженные данные после сигнала этого fence, затем освободите fence.

<a id="family-synchronization-fence"></a>
### Fence и ожидание завершения

- `image\gpu\SDL_GetRenderVSync` — Получить настройку вертикальной синхронизации средства отрисовки.
- `image\gpu\SDL_QueryGPUFence` — Проверить состояние объекта синхронизации fence.
- `image\gpu\SDL_ReleaseGPUFence` — Освободить fence, полученный через `SDL_SubmitGPUCommandBufferAndAcquireFence`.
- `image\gpu\SDL_SetRenderVSync` — Переключить VSync заданного рендерера.
- `image\gpu\SDL_SubmitGPUCommandBufferAndAcquireFence` — Передать буфер команд на выполнение GPU и получить связанный с ним fence.
- `image\gpu\SDL_WaitForGPUFences` — Заблокировать поток до срабатывания указанных объектов синхронизации fence.
- `image\gpu\SDL_WaitForGPUIdle` — Заблокировать поток до завершения всей работы GPU.
- `image\gpu\glAsyncCopyBufferSubDataNVX`
- `image\gpu\glAsyncCopyImageSubDataNVX`
- `image\gpu\glClientWaitSemaphoreui64NVX`
- `image\gpu\glClientWaitSync`
- `image\gpu\glClientWaitSyncAPPLE`
- `image\gpu\glCreateProgressFenceNVX`
- `image\gpu\glCreateSyncFromCLeventARB`
- `image\gpu\glDeleteFencesAPPLE`
- `image\gpu\glDeleteFencesNV`
- `image\gpu\glDeleteSync`
- `image\gpu\glDeleteSyncAPPLE`
- `image\gpu\glFenceSync`
- `image\gpu\glFenceSyncAPPLE`
- `image\gpu\glFinish`
- `image\gpu\glFinishAsyncSGIX`
- `image\gpu\glFinishFenceAPPLE`
- `image\gpu\glFinishFenceNV`
- `image\gpu\glFinishObjectAPPLE`
- `image\gpu\glFinishTextureSUNX`
- `image\gpu\glGenFencesAPPLE`
- `image\gpu\glGenFencesNV`
- `image\gpu\glGetFenceivNV`
- `image\gpu\glGetSynciv`
- `image\gpu\glGetSyncivAPPLE`
- `image\gpu\glImportSyncEXT`
- `image\gpu\glIsFenceAPPLE`
- `image\gpu\glIsFenceNV`
- `image\gpu\glIsSync`
- `image\gpu\glIsSyncAPPLE`
- `image\gpu\glMulticastWaitSyncNV`
- `image\gpu\glPollAsyncSGIX`
- `image\gpu\glSetFenceAPPLE`
- `image\gpu\glSetFenceNV`
- `image\gpu\glSignalVkFenceNV`
- `image\gpu\glSyncTextureINTEL`
- `image\gpu\glTestFenceAPPLE`
- `image\gpu\glTestFenceNV`
- `image\gpu\glWaitSemaphoreEXT`
- `image\gpu\glWaitSemaphoreui64NVX`
- `image\gpu\glWaitSync`
- `image\gpu\glWaitSyncAPPLE`
- `image\gpu\glWaitVkSemaphoreNV`

<a id="family-synchronization-barrier"></a>
### Барьеры памяти

- `image\gpu\glBlendBarrierKHR`
- `image\gpu\glBlendBarrierNV`
- `image\gpu\glFramebufferFetchBarrierEXT`
- `image\gpu\glFramebufferFetchBarrierQCOM`
- `image\gpu\glMemoryBarrier`
- `image\gpu\glMemoryBarrierByRegion`
- `image\gpu\glMemoryBarrierEXT`
- `image\gpu\glMulticastBarrierNV`
- `image\gpu\glTextureBarrier`
- `image\gpu\glTextureBarrierNV`

<a id="family-synchronization-interop"></a>
### Внешняя память и семафоры

- `image\gpu\glAcquireKeyedMutexWin32EXT`
- `image\gpu\glCreateSemaphoresNV`
- `image\gpu\glDeleteSemaphoresEXT`
- `image\gpu\glGenSemaphoresEXT`
- `image\gpu\glGetSemaphoreParameterivNV`
- `image\gpu\glGetSemaphoreParameterui64vEXT`
- `image\gpu\glImportSemaphoreFdEXT`
- `image\gpu\glImportSemaphoreWin32HandleEXT`
- `image\gpu\glImportSemaphoreWin32NameEXT`
- `image\gpu\glIsSemaphoreEXT`
- `image\gpu\glReleaseKeyedMutexWin32EXT`
- `image\gpu\glSemaphoreParameterivNV`
- `image\gpu\glSemaphoreParameterui64vEXT`
- `image\gpu\glSignalSemaphoreEXT`
- `image\gpu\glSignalSemaphoreui64NVX`
- `image\gpu\glSignalVkSemaphoreNV`

<a id="family-synchronization-submission"></a>
### Отправка и видимость команд

- `image\gpu\SDL_FlushRenderer` — Отправить отложенные команды и состояние контекста отрисовки на выполнение.
- `image\gpu\glFlush`
- `image\gpu\glFlushMappedBufferRange`
- `image\gpu\glFlushMappedBufferRangeAPPLE`
- `image\gpu\glFlushMappedBufferRangeEXT`
- `image\gpu\glFlushMappedNamedBufferRange`
- `image\gpu\glFlushMappedNamedBufferRangeEXT`
- `image\gpu\glFlushPixelDataRangeNV`
- `image\gpu\glFlushRasterSGIX`
- `image\gpu\glFlushStaticDataIBM`
- `image\gpu\glFlushVertexArrayRangeAPPLE`
- `image\gpu\glFlushVertexArrayRangeNV`

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
